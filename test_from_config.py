import argparse
import time
from pathlib import Path

import yaml

from formula_reader import LClausalFormReader


def parse_config(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        parsed = yaml.safe_load(handle)

    if not isinstance(parsed, dict) or "clauses" not in parsed:
        raise ValueError("The config file must contain a top-level 'clauses' entry")

    return parsed


def run_tests_from_config(config_path: str):
    path = Path(config_path)
    config = parse_config(path)

    clauses = config.get("clauses", [])
    if not clauses:
        raise ValueError(f"No clauses were found in {path}")

    print("\n" + "=" * 80)
    print(f"RUNNING TESTS FROM CONFIG: {path}")
    print("=" * 80 + "\n")

    results = []
    total_time = 0.0
    successful_tests = 0

    print(f"{'Test':<8} {'Status':<12} {'Time (s)':<12}")
    print("-" * 80)

    for idx, clause in enumerate(clauses, 1):
        start_time = time.time()
        try:
            reader = LClausalFormReader()
            reader.read_L_clause(clause)
            status = reader.solve(debug=False)
            elapsed = time.time() - start_time
            total_time += elapsed
            if status == "SAT":
                successful_tests += 1
            results.append({"test": idx, "status": status, "time": elapsed})
            print(f"{idx:<8} {status:<12} {elapsed:<12.4f}")
        except Exception as exc:  # pragma: no cover - defensive fallback
            elapsed = time.time() - start_time
            total_time += elapsed
            results.append(
                {"test": idx, "status": "ERROR", "time": elapsed, "error": str(exc)}
            )
            print(f"{idx:<8} {'ERROR':<12} {elapsed:<12.4f}")

    print("\n" + "=" * 80)
    print("STATISTICS")
    print("=" * 80)
    print(f"Total Tests:          {len(results)}")
    print(f"Successful Tests:     {successful_tests}")
    print(f"Failed Tests:         {len(results) - successful_tests}")
    print(f"Total Time:           {total_time:.4f}s")
    print(f"Average Time:         {total_time / len(results):.4f}s")
    print("=" * 80 + "\n")

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Run the Łukasiewicz SAT solver over clauses from a YAML config file."
    )
    parser.add_argument("config", help="Path to the YAML config file")
    args = parser.parse_args()

    run_tests_from_config(args.config)


if __name__ == "__main__":
    main()
