FROM python:3.12-slim@sha256:a6e34c598f2467ed0e9a8d349809fcd8b5c603269512df273a0bb1784edc11b1

# Install from the base image's signed Debian repositories. Build with an
# empty context so the application and its local settings never enter this image.
RUN apt-get update \
    && apt-get install --yes --no-install-recommends ffmpeg \
    && dpkg --verify ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Verify the tools specifically. The slim base intentionally omits man pages
# and docs in the package's more general dpkg verification above.
RUN awk '$2 == "usr/bin/ffmpeg" || $2 == "usr/bin/ffprobe" { print $1 "  /" $2 }' \
        /var/lib/dpkg/info/ffmpeg.md5sums > /tmp/video-decoder.md5sums \
    && test "$(wc -l < /tmp/video-decoder.md5sums)" -eq 2 \
    && md5sum --check --strict /tmp/video-decoder.md5sums \
    && rm /tmp/video-decoder.md5sums

LABEL org.hustlytasker.video-decoder="1"
USER 65534:65534
