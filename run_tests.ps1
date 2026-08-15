cd "c:\Users\me\Desktop\speccon projects\barron-defects-system"

Write-Output "`n===== FULL TEST SUITE =====" | Tee-Object -FilePath "docs\test_run_log.txt"
python -m pytest tests/test_app.py -v --tb=long 2>&1 | Tee-Object -Append -FilePath "docs\test_run_log.txt"

Write-Output "`n===== BUG DEMONSTRATION (BEFORE FIX) =====" | Tee-Object -Append -FilePath "docs\test_run_log.txt"
python tests/buggy_demo.py 2>&1 | Tee-Object -Append -FilePath "docs\test_run_log.txt"

Write-Output "`n===== BUG DEMONSTRATION (AFTER FIX) =====" | Tee-Object -Append -FilePath "docs\test_run_log.txt"
python tests/fixed_demo.py 2>&1 | Tee-Object -Append -FilePath "docs\test_run_log.txt"

Write-Output "`nLog saved to docs\test_run_log.txt"
