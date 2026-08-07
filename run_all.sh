#!/bin/bash

echo "Preparing dataset..."
python scripts/prepare_dataset.py

echo "Running benchmark..."
python -m bench.harness

echo "Generating report..."
python analysis/generate_report.py

echo "Done!"