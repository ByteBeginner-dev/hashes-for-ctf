def decrypt_rail_fence(ciphertext, key):
    rail = [['\n' for i in range(len(ciphertext))] for j in range(key)]
    direction = None
    row, col = 0, 0

    for i in range(len(ciphertext)):
        if row == 0:
            direction = True
        if row == key - 1:
            direction = False
        
        rail[row][col] = '*'
        col += 1

        if direction:
            row += 1
        else:
            row -= 1

    index = 0
    for i in range(key):
        for j in range(len(ciphertext)):
            if rail[i][j] == '*' and index < len(ciphertext):
                rail[i][j] = ciphertext[index]
                index += 1

    result = []
    row, col = 0, 0
    for i in range(len(ciphertext)):
        if row == 0:
            direction = True
        if row == key - 1:
            direction = False
        
        result.append(rail[row][col])
        col += 1

        if direction:
            row += 1
        else:
            row -= 1
    
    return "".join(result)

# Example
encrypted_text = "CEEDOEUVJPUARAGI"
key = 6
print(decrypt_rail_fence(encrypted_text, key))
