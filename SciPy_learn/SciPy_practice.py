from scipy import stats

scores = [72, 75, 78, 80, 85]
print(stats.mean(scores))
print(stats.ttest_1samp(scores, popmean=70))