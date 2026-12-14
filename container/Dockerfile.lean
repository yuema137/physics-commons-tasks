FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl ca-certificates zstd build-essential libgmp-dev \
    && rm -rf /var/lib/apt/lists/*

RUN set -eu; \
    case "$(dpkg --print-architecture)" in \
      amd64) lean_arch=linux; lean_sha=41dc6a6ec143ece8ed4ba4c4c6978c91f21ad5cbe3c4e7728ad31b869961dc17 ;; \
      arm64) lean_arch=linux_aarch64; lean_sha=e5b8ca631c1a5dce9e8477664f01543cf192737d63b3fbef43f3fae176efdabe ;; \
      *) exit 1 ;; \
    esac; \
    curl --retry 3 -fL "https://github.com/leanprover/lean4/releases/download/v4.34.0-rc1/lean-4.34.0-rc1-${lean_arch}.tar.zst" -o /tmp/lean.tar.zst; \
    echo "${lean_sha}  /tmp/lean.tar.zst" | sha256sum -c -; \
    mkdir /opt/lean; \
    tar --zstd -xf /tmp/lean.tar.zst --strip-components=1 -C /opt/lean; \
    rm /tmp/lean.tar.zst

ENV PATH="/opt/lean/bin:${PATH}"
RUN git init /opt/mathlib \
    && git -C /opt/mathlib remote add origin https://github.com/leanprover-community/mathlib4.git \
    && git -C /opt/mathlib fetch --depth 1 origin de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11 \
    && git -C /opt/mathlib checkout --detach FETCH_HEAD \
    && git config --system --add safe.directory /opt/mathlib
WORKDIR /opt/mathlib
RUN lake exe cache get \
    Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean \
    Mathlib/Topology/Algebra/InfiniteSum/Real.lean \
    Mathlib/Analysis/Calculus/Deriv/Basic.lean Mathlib/Tactic.lean \
    Mathlib/Analysis/SpecialFunctions/Log/Basic.lean \
    Mathlib/Analysis/SpecialFunctions/Pow/Real.lean \
    Mathlib/Analysis/Real/Sqrt.lean Mathlib/Topology/Defs/Filter.lean
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /task
