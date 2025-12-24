def generate_matrix(key):
    # pastram litere alfabetice, majuscule
    # inlocuire J cu I
    key = key.upper().replace('J', 'I')
    cleaned_key = ""
    for char in key:
        if char.isalpha() and char not in cleaned_key:
            cleaned_key += char  # eliminare duplicate

    # completare tabla cu restul alfabetului (fara J) in ordine alfabetica (excludere litere folosite)
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    for char in alphabet:
        if char not in cleaned_key:
            cleaned_key += char
            
    # creare matrice 5x5
    matrix = [list(cleaned_key[i:i+5]) for i in range(0, 25, 5)]
    return matrix

def preprocess_text(text, for_encryption=True):

    # transformare diacritice (ș->S, ț->T, ă->A, î->I, â->A)
    replacements = {
        'Ă': 'A', 'Â': 'A', 'Î': 'I', 'Ș': 'S', 'Ț': 'T',
        'ă': 'a', 'â': 'a', 'î': 'i', 'ș': 's', 'ț': 't'
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
        
    # convertire in majuscule/caractere
    text = "".join(filter(str.isalpha, text.upper().replace('J', 'I')))
    
    if not for_encryption:
        return text

    processed = ""
    i = 0
    while i < len(text):
        char1 = text[i]
        processed += char1
        
        if i + 1 < len(text):
            char2 = text[i+1]
            if char1 == char2:
                # litere identice - insertie X (sau Z pentru X)
                processed += 'Z' if char1 == 'X' else 'X'
                i += 1
            else:
                processed += char2
                i += 2
        else:
            # litera fara pereche - padding (X sau Z daca se termina in X)
            processed += 'Z' if char1 == 'X' else 'X'
            i += 1
            
    # diagrame (impartire)
    return [processed[i:i+2] for i in range(0, len(processed), 2)]

def find_position(matrix, char):
    for r, row in enumerate(matrix):
        if char in row:
            return r, row.index(char)

def playfair_logic(matrix, diagrams, mode='encrypt'):
    result = ""
    shift = 1 if mode == 'encrypt' else -1
    
    for d in diagrams:
        r1, c1 = find_position(matrix, d[0])
        r2, c2 = find_position(matrix, d[1])
        
        if r1 == r2:
            # aceeasi linie - shift dreapta (criptare) sau stanga (decriptare)
            result += matrix[r1][(c1 + shift) % 5]
            result += matrix[r2][(c2 + shift) % 5]
        elif c1 == c2:
            # aceeasi coloana - shift jos (criptare) sau sus (decriptare)
            result += matrix[(r1 + shift) % 5][c1]
            result += matrix[(r2 + shift) % 5][c2]
        else:
            # dreptunghi - swap coloane
            result += matrix[r1][c2]
            result += matrix[r2][c1]
    return result

# teste obligatorii
def main():
    # citire date de la utilizator
    key = input("Enter Key: ")
    mode = input("Mode (encrypt/decrypt): ").lower()
    message = input("Enter Message: ")
    
    # generare matrice dupa cheie
    matrix = generate_matrix(key)
    
    # matrice generata
    print("\nPlayfair Matrix:")
    for row in matrix: print(" ".join(row))
    
    if mode == 'encrypt':
        diagrams = preprocess_text(message)
        print(f"Diagrams: {diagrams}") # afisare
        print(f"Result: {playfair_logic(matrix, diagrams, 'encrypt')}")
    else:
        # decriptare - direct perechi (2 litere)
        diagrams = [message[i:i+2] for i in range(0, len(message), 2)]
        print(f"Result: {playfair_logic(matrix, diagrams, 'decrypt')}")

if __name__ == "__main__":
    main()