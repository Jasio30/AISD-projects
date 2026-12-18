def brute_force(c, weights, values, n):

    max_val = 0
    
    for x in range(1, 2**n):

        bin_x = bin(x)[2:].zfill(n)
        
        weight_sum = 0
        value_sum = 0
        
        for i in range(n):
            if bin_x[i] == '1':
                weight_sum += weights[i]
                value_sum += values[i]
                
        if weight_sum <= c:
            if value_sum > max_val:
                max_val = value_sum
                
    return max_val


def dynamic(c, weights, values, n):

    v = []
    for i in range(n + 1):
        row = [0] * (c + 1)
        v.append(row)
        
    for i in range(1, n + 1):
        for j in range(1, c + 1):

            item_weight = weights[i-1]
            item_value = values[i-1]
            
            if item_weight > j:
                v[i][j] = v[i-1][j]
                
            else:
                cand_1 = v[i-1][j]
                cand_2 = v[i-1][j - item_weight] + item_value
                
                if cand_1 > cand_2:
                    v[i][j] = cand_1
                else:
                    v[i][j] = cand_2
                    
    return v[n][c]
