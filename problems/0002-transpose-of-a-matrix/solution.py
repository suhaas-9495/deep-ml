def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
	m,n = len(a), len(a[0])
	trans_a=[[0]*m for _ in range(n)]
	for i in range(n):
		for j in range(m):
			trans_a[i][j] = a[j][i]
		
	return trans_a