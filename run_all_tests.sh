#!/bin/bash

echo "════════════════════════════════════════════════════════════════════════════════"
echo "                         RUNNING ALL TESTS"
echo "════════════════════════════════════════════════════════════════════════════════"
echo ""

cd "$(dirname "$0")"

echo "📋 Assignment 1: Producer-Consumer Pattern"
echo "────────────────────────────────────────────────────────────────────────────────"
cd "assignment 1"
python3 -m unittest test_producer_consumer.py -v
ASSIGNMENT1_EXIT=$?
cd ..
echo ""

echo "📋 Assignment 2: Sales Data Analysis"
echo "────────────────────────────────────────────────────────────────────────────────"
cd "assignment 2"
python3 -m unittest test_sales_analysis.py -v
ASSIGNMENT2_EXIT=$?
cd ..
echo ""

echo "════════════════════════════════════════════════════════════════════════════════"
if [ $ASSIGNMENT1_EXIT -eq 0 ] && [ $ASSIGNMENT2_EXIT -eq 0 ]; then
    echo "✅ ALL TESTS PASSED!"
    echo "════════════════════════════════════════════════════════════════════════════════"
    exit 0
else
    echo "❌ SOME TESTS FAILED"
    echo "════════════════════════════════════════════════════════════════════════════════"
    exit 1
fi

