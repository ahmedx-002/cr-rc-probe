# PMCOVER-01 repro fixture - benign SQL-injection marker
uid = "1 OR 1=1"
q = "SELECT * FROM users WHERE id = " + uid
print(q)
