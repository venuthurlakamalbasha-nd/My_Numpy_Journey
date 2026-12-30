# Student Marks Analysis

Analyses marks of six students in three subjects. The data is invented.

## Features
- Total and average per student
- Highest and lowest marks per subject
- Pass and fail lists
- Subject-wise averages
- Ranked performance report

## Run
```bash
python student_marks_analysis.py
```

## Output
```text
STUDENT PERFORMANCE (ranked by total)
1. Charu   total=275  average=91.67  Pass
2. Asha    total=259  average=86.33  Pass
3. Esha    total=209  average=69.67  Pass
4. Dinesh  total=146  average=48.67  Fail
5. Bharat  total=135  average=45.00  Pass
6. Farid   total=131  average=43.67  Fail

Passed: Asha, Bharat, Charu, Esha
Failed: Dinesh, Farid

SUBJECT-WISE ANALYSIS
Maths    average=62.50 highest=95 (Charu) lowest=30 (Dinesh)
Science  average=63.17 highest=92 (Asha) lowest=33 (Farid)
English  average=66.83 highest=91 (Charu) lowest=48 (Farid)

Class topper: Charu
Class average: 64.17
Pass percentage: 66.7%
```

## NumPy concepts used
Arrays, `axis`, aggregation, Boolean masks, `argmax`/`argmin`, `argsort`, `np.all`.

## Ideas to extend
- Add grades with `np.where`
- Read marks from a CSV with `np.loadtxt`
