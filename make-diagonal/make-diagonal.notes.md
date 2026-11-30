make_diagonal([3, 7, 2])

np_arr = np.array(v)          -&gt; [3 7 2], shape (3,), dtype int64

len_arr = len(np_arr)         -&gt; 3

diag_matrix = np.zeros((3,3), dtype=int64)

                              -&gt; [[0 0 0]

                                  [0 0 0]

                                  [0 0 0]]

loop i in range(3):

  i=0: diag_matrix[0,0] = np_arr[0] = 3

       -&gt; [[3 0 0]

           [0 0 0]

           [0 0 0]]

  i=1: diag_matrix[1,1] = np_arr[1] = 7

       -&gt; [[3 0 0]

           [0 7 0]

           [0 0 0]]

  i=2: diag_matrix[2,2] = np_arr[2] = 2

       -&gt; [[3 0 0]

           [0 7 0]

           [0 0 2]]

return diag_matrix            -&gt; shape (3,3)

Math: D[i][j] = v[i] if i == j else 0