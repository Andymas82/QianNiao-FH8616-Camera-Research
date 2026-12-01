#!/bin/sh
# Read-only diagnostics for an authenticated shell on your own camera.
# Review output before sharing; it may identify the device.
set -eu
printf '\n=== Kernel ===\n'
uname -a
printf '\n=== CPU ===\n'
cat /proc/cpuinfo
printf '\n=== Memory ===\n'
free
printf '\n=== Storage ===\n'
df -h
printf '\n=== Identity ===\n'
id
