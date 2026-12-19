---
okf_version: "0.2"
title: "Native distribution: measurements"
description: "Method, raw runs and caveats: the Charter service's start, memory and size as native, jar, JDK 25 AOT cache and jlink on linux-x64, and a native-image cross-target test."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Reference
tags: [research, native-build, graalvm, measurements]
related:
  - research/native-distribution-2026-12
---

# Native distribution: measurements

*Research evidence, 18 December 2026, for
[Native distribution of the Java services](./README.md). Architectural
view: deployment view. All of this is **observation** on one machine. It
is not a distribution of results, and nothing was run on macOS.*

## Environment

- **Machine:** a cloud sandbox, linux-x64 (Intel Xeon at 2.30 GHz),
  4 vCPU, 15 GB RAM.
- **Charter:** `open-kitty/spec-kitty-charter` at
  `1c208edbab7efbe3bfae4f0cf88ae122b4347569`, copied to a scratch
  directory. Release tags were fetched so the build could resolve the
  packs contract.
- **JVM:** Temurin `25.0.5+8` (`/usr/lib/jvm/temurin-25`). The sandbox's
  `JAVA_TOOL_OPTIONS` and `_JAVA_OPTIONS` (proxy settings and a disabled
  intrinsic) were unset for every timed run.
- **GraalVM:** Oracle GraalVM `25.0.2+10.1` (`native-image 25.0.2
  2026-01-20`), from `download.oracle.com`. Its SHA-256 was checked
  against the publisher's `.sha256`. Charter's workflow uses GraalVM
  **CE** 25.0.2, which was not reachable here (github.com was blocked for
  this session). The builder is shared, but sizes and times may differ
  from CE.

## Builds

| Build | Command | Result |
|---|---|---|
| Jar | `./gradlew --no-daemon :deployable:bootJar -x test` (Temurin 25) | 9 min 46 s, including a first dependency download; `deployable-0.1.0-SNAPSHOT.jar`, 32,453,487 bytes |
| Native | `./gradlew --no-daemon -Pcharter.nativeImageHeap=8g "-Dorg.gradle.jvmargs=-Xmx2g -XX:MaxMetaspaceSize=768m" :deployable:nativeCompile -Pcharter.native=true`, with `JAVA_HOME` and `GRAALVM_HOME` set to the GraalVM | 9 min 25 s for the task; native-image "Finished generating 'spec-kitty-charter-service' in 4m 54s"; **Peak RSS 7.13 GB**, CPU load 3.57; GC 35.7 s (12.1%). Binary: 136,382,728 bytes; dynamically linked to `libz` and `libc` |
| Extracted jar | `java -Djarmode=tools -jar <jar> extract --destination ext` | The Spring Boot layout for CDS and AOT caches |
| AOT cache (JDK 25, JEP 483/514/515) | A training run: `java -XX:AOTCacheOutput=app.aot -Dspring.context.exit=onRefresh -jar ext/deployable-0.1.0-SNAPSHOT.jar ...` (command not recorded in full) | 9.3 s; `app.aot`, 79,962,112 bytes; one class skipped ("Unlinked class not supported by AOTClassLinking") |
| jlink runtime | `jdeps --print-module-deps` gave `java.base,java.compiler,java.desktop,java.instrument,java.naming,java.net.http,java.prefs,java.scripting,java.security.jgss,java.sql,jdk.jfr,jdk.management,jdk.unsupported`, plus `jdk.crypto.ec`; `jlink --strip-debug --no-header-files --no-man-pages --compress zip-6` | 65 MB on disk; 41.2 MB `.tgz` alone; 70.1 MB `.tgz` with the jar and `lib/`; 89.3 MB with a cache trained on this runtime (77,950,976 bytes; training command not recorded) |
| Native, compressed | Python `zipfile` deflate (as a wheel would hold it); `gzip -9` | 52,909,495 bytes; 52,718,196 bytes |

**jmods.** The Temurin 25.0.5 JDK here has no `jmods/` directory, and
jlink linked from the run-time image (JEP 493).

- **Interpretation.** Building a jlink image for another OS needs that
  OS's JDK with `jmods`.
- Whether a given vendor's JDK 25 ships them was not checked.

**A first attempt used Java 21's `jlink`.** That was the one on `PATH`, and
the resulting runtime refused the class files (version 69 against 65). It
was discarded and rebuilt with Temurin 25's tools. It is recorded so that
nobody repeats it.

## Start time and memory

**Harness.** The harness starts the artefact with a token in `CHARTER_TOKEN`,
`--server.port=<free port>` and
`--configRootLocation scripts/release/smoke/config-root` (Charter's smoke
pack). It does the following:

- polls `GET /api/v1/info` with the bearer token every 20 ms (curl,
  `--noproxy '*'`);
- records the milliseconds from spawn to the first `200`;
- waits 2 s, reads the process RSS with `ps`, and stops the process.

The measured interval includes `curl`'s own start. NFR-001's target is 5 s
(`service-native.yml`, "NFR-001's 5 s").

```bash
#!/usr/bin/env bash
# time-start.sh <runs> <label> <cmd...>
set -uo pipefail
runs=$1; label=$2; shift 2
R=<charter checkout>/scripts/release/smoke/config-root
export CHARTER_TOKEN=0123456789abcdef0123456789abcdef01234567
for i in $(seq 1 $runs); do
  port=$((18180+i)); t0=$(date +%s%N)
  env -u _JAVA_OPTIONS -u JAVA_TOOL_OPTIONS "$@" --server.port=$port --configRootLocation "$R" > run-$label-$i.log 2>&1 &
  pid=$!
  while :; do
    c=$(curl --noproxy '*' -s -o /dev/null -w '%{http_code}' -H "Authorization: Bearer $CHARTER_TOKEN" http://127.0.0.1:$port/api/v1/info)
    [ "$c" = 200 ] && break
    kill -0 $pid 2>/dev/null || { echo "$label run $i: exited"; break; }
    sleep 0.02
  done
  t1=$(date +%s%N); sleep 2
  rss=$(ps -o rss= -p $pid | tr -d ' ')
  echo "$label run $i: first-200 $(( (t1-t0)/1000000 )) ms, RSS $((rss/1024)) MB"
  kill $pid; wait $pid 2>/dev/null
done
```

### Runs, uncontended

The final series ran back to back after both builds had finished.

| Arrangement | Command | First `200` (ms), runs 1–5 | RSS (MB) |
|---|---|---|---|
| Native | `spec-kitty-charter-service` | 208, 190, 186, 200, 177 | 150, 151, 150, 150, 150 |
| Jar | `java -jar deployable-0.1.0-SNAPSHOT.jar` | 4338, 4141, 4558, 4291, 4529 | 303, 344, 327, 328, 304 |
| Jar + AOT cache | `java -XX:AOTCache=app.aot -jar ext/...jar` | 2015, 1727, 2060, 1983, 1975 | 353, 363, 359, 351, 357 |
| jlink runtime + jar | `rt/bin/java -jar ext/...jar` | 3213, 3312, 3838, 3425, 4007 | 330, 333, 327, 322, 328 |
| jlink + AOT cache | `rt/bin/java -XX:AOTCache=rt.aot -jar ext/...jar` | 1860, 2055, 2071, 2653, 2201 | 358, 360, 359, 357, 359 |

The `ext/...jar` paths are abbreviated (command not recorded in full).

### Earlier runs, also uncontended (before the native build)

| Arrangement | First `200` (ms) | RSS (MB) |
|---|---|---|
| Jar | 4547, 4320, 4169, 3833, 4754 | 349, 354, 294, 337, 333 |
| Extracted jar | 3544, 3546, 3842, 3485, 4024 | 293, 284, 288, 298, 293 |
| Extracted jar + AOT cache | 1924, 1704, 2021, 1914, 2106 | 354, 355, 360, 366, 359 |

The commands for these runs were not recorded.

A jlink series of 4551–4988 ms ran **while the native build was running**.
It is contended, and it is not used.

## Cross-target builds

**Interpretation.** These results support #80's hypothesis, for this
version.

`Hello.java` (one `println`) was compiled with GraalVM's `javac`, then run
through `native-image --target=<t> -cp . Hello hello-<t>` on the linux-x64
host:

| `--target` | Result |
|---|---|
| `darwin-aarch64` | Failed: `VMError$HostedError: InternalFeature defined by com.oracle.svm.hosted.foreign.ForeignFunctionsFeature unexpectedly failed with a(n) java.lang.ClassCastException` |
| `windows-amd64` | Failed after 6.1 s: `Substitution target for com.oracle.svm.core.jdk.buildtimeinit.Target_java_io_WinNTFileSystem_BuildTime is not loaded` |
| `linux-aarch64` | Failed: the same `ForeignFunctionsFeature` error |
| (none: host) | Built in 38.6 s; 6.6 MB ELF; prints `hi` |

## What was not measured

- **Anything on macOS or Windows.** In particular, macOS start time,
  Gatekeeper behaviour and the size of the macOS binary.
- **The Events services**, read or write: their size, start time and build
  peak.
- **Start time on a cold disk**, or on a smaller laptop. The first `200`
  is not the readiness Core's launcher uses (its 15 s health budget).
- **More than five runs** per arrangement, and more than one build.
- **GraalVM CE builds** (Oracle GraalVM was used), and native-image under
  the macOS runner's 4g heap.
