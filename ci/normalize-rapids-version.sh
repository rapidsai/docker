#!/bin/bash
# Copyright (c) 2026, NVIDIA CORPORATION & AFFILIATES. All rights reserved.

# Normalize a RAPIDS version to the YY.MM form used in Docker Hub image tags.
#
# Accepts YY.MM, YY.MM.PP, vYY.MM or vYY.MM.PP. A leading "v" and the patch
# component are stripped, and a GitHub Actions notice is printed whenever the
# value had to be changed. Anything else is rejected.
#
# Usage: normalize-rapids-version.sh <version>
# Writes "rapids_ver=<YY.MM>" to $GITHUB_OUTPUT.

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "::error::usage: $0 <version>" >&2
    exit 2
fi

: "${GITHUB_OUTPUT:?GITHUB_OUTPUT must be set}"

input="$1"
pattern='^v?([0-9]{2}\.[0-9]{2})(\.[0-9]+)?$'

if [[ ! "${input}" =~ ${pattern} ]]; then
    echo "::error::RAPIDS_VER '${input}' is not a RAPIDS version (expected YY.MM, optionally with a leading 'v' or a '.PP' patch component)" >&2
    exit 1
fi

normalized="${BASH_REMATCH[1]}"

if [[ "${normalized}" != "${input}" ]]; then
    echo "::notice title=RAPIDS_VER normalized::Normalized RAPIDS_VER '${input}' to '${normalized}' (stripped leading 'v' and/or patch component) to match Docker Hub image tags"
fi

echo "rapids_ver=${normalized}" >> "${GITHUB_OUTPUT}"
