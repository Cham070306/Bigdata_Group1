#!/usr/bin/env bash
# Run the independent suites against the three reviewed trees.
set -euo pipefail

qa_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$qa_dir" rev-parse --show-toplevel)
python_bin="$repo/.venv/bin/python"
main_ref=${QA_MAIN_REF:-6ce8da4fb0ff3dbd9a26945dd3c76b45a7eacc2a}
daily_ref=${QA_DAILY_REF:-3bedb266df26cde6dd7af62a632a3ad2fb3e51d5}
low_ref=${QA_LOW_REF:-c4b1fdd795f2614cdb693e54475b16412b7f103e}
scratch=$(mktemp -d "${TMPDIR:-/tmp}/exercise02-qa.XXXXXX")
trap 'rm -rf -- "$scratch"' EXIT

export PYSPARK_PYTHON="$python_bin"
export PYTHONDONTWRITEBYTECODE=1
export SPARK_LOCAL_IP=${SPARK_LOCAL_IP:-127.0.0.1}

git clone --quiet --bare --no-hardlinks "$repo" "$scratch/git"
qa_git() {
    git --git-dir="$scratch/git" "$@"
}
integration=$(qa_git merge-tree --write-tree "$main_ref" "$low_ref")
if ! qa_git merge-base --is-ancestor "$daily_ref" "$low_ref"; then
    printf '%s\n' 'Run the three-tree integration separately. The selected Low Battery commit no longer includes Daily Count.' >&2
    exit 2
fi

existing=()
if [[ -d "$repo/exercise_02/data/telemetry" ]]; then
    existing=(--existing-parquet "$repo/exercise_02/data/telemetry")
fi

result=0
for label in daily low integrated; do
    profile=full
    case "$label" in
        daily) revision=$daily_ref; profile=daily ;;
        low) revision=$low_ref ;;
        integrated) revision=$integration ;;
    esac
    mkdir "$scratch/$label"
    qa_git archive "$revision" | tar -x -C "$scratch/$label"
    if [[ $label == daily ]]; then
        qa_git show "$main_ref:exercise_02/data/telemetry.csv" > "$scratch/sample.csv"
    fi
    "$python_bin" "$qa_dir/test_telemetry.py" --snapshot "$scratch/$label" \
        --profile "$profile" --sample "$scratch/sample.csv" --label "$label" \
        ${existing[@]+"${existing[@]}"} || result=1
done
exit "$result"
