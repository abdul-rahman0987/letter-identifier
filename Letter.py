letters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
vowels = ["a","i","o",'u','e']
consonants = ['b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z']
inp = input("Enter a letter: ")

if inp in letters:
    if inp in vowels:
        print(inp,"is a Vowel!")
    elif inp in consonants:
        print(inp,"is a Consonant!")    
else:
 print("Invalid input!")
