#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="/media/zhao/Data1/task/SRTP"
AGENT_ROOT="${PROJECT_ROOT}/量化Agent实验"
GPTQ_PYTHON="${PROJECT_ROOT}/论文复现/Quantize_with_Confidence_Code_Generation/.venv-gptqmodel/bin/python"
BENCHMARK_PYTHON="${AGENT_ROOT}/.venv-agent/bin/python"

if [[ ! -x "${GPTQ_PYTHON}" || ! -x "${BENCHMARK_PYTHON}" ]]; then
  echo "Required Python environment is missing." >&2
  exit 1
fi

BENCHMARK_SITE="$("${BENCHMARK_PYTHON}" -c 'import site; print(site.getsitepackages()[0])')"
export PYTHONPATH="${BENCHMARK_SITE}${PYTHONPATH:+:${PYTHONPATH}}"

exec "${GPTQ_PYTHON}" "${AGENT_ROOT}/scripts/run_local_eval.py" "$@"
