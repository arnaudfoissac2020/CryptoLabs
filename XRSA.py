

def gcd(a,b):
    while b!= 0:
        #your code goes here
        #write procedure to computed gcd
        c = a % b
        a = b
        b = c
    return a

def modinv(a, m) :
    for x in range (1, m):
        #your code goes here
        #find modular inverse
        if (a * x) % m == 1:
            return x
    return None

def coprimes(a) :
    l =[]
    for x in range (2, a):
        if (gcd(a,x) == 1) and modinv(x, phi) != None:
            l.append(x)
    for y in l:
        if y == modinv(y, phi):
            l.remove(y)
    return l

def encrypt_block (m) :
    c = modinv(m**e, n)
    if c == None : raise Exception ("No modular multpilicative inverse for block " + str(m))
    return c
def decrypt_block(c) :
    m = modinv( c**d, n)
    if m == None : raise Exception ("No modular multpilicative inverse for block " + str(c))
    return m

def encrypt_string(s) :
    return ''.join([chr(encrypt_block(ord(x))) for x in list(s)])
def decrypt_string(s) :
    return ''.join([chr(decrypt_block(ord(x))) for x in list(s)])


p = 23
q = 17
print ("Choosen primes : p= " +str(p)+ "q=" + str(q) + "\n")
n = p *q
print("n = p *q = " + str(n)  +"\n")
phi = (p-1) * (q -1)
print ("Euler's function (totient) [phi(n)] : " + str(phi) +"\n")

print("Choose an e from a below coprimes array :\n")
print(str(coprimes(phi)))
e = 41
print("you choose e = ", e)
d = modinv(e, phi)
print("Public Key Pair : (e = "+ str(e)+", n=" + str(n)+"\n")
print("Private Key Pair : (e = "+ str(d)+", n=" + str(n)+"\n")

clear_message = input("Type your message in : \n")

enc = encrypt_string(clear_message)
print("Encrypted Message", enc)

dec = decrypt_string(enc)
print("Decrypted message :", dec)
