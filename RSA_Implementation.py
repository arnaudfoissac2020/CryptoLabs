import math

class RSA_Implementation :
    def MyGcd(self, p, q) :
        if(p == q or p < 0 or q< 0) :
            raise Exception("Invalid p, q arguments")
        #Implement Euclide Algorithm
        valMax = max(p,q)
        valMin = min(p,q)
        while(valMax != valMin) :
            diff = valMax - valMin
            valMax = max(diff, valMin)
            valMin = min (diff, valMin)
        return valMin
    
    def MyModinv(a, m) :
        for x in range (1, m):
            #your code goes here
            #find modular inverse
            if (a * x) % m == 1:
                return x
        return None

    def MyCoPrime(self, a, b) :
        return self.MyGcd(a, b) == 1 & self.MyModInv(a, b) != None
    
    def MyDefineK(self, totient) :
        for i in range (2, totient-1, 1) :
            if self.MyCoPrime(totient, i) : return i
        return -1
    

    def MyModInv(self, K, tot) :
        for x in range (1, tot) :
            if((x*K)%tot == 1) :
                return x
        return -1
    
    def MyApplyTransfo(self, m, n, key ):
        return m ** key % n
    
def main():
    myRsa = RSA_Implementation()
    #Pick p and q prime numbers
    p = 23
    q = 17
    # compute N = p * q
    N = p * q
    totient = (p-1) * (q-1)
    # Pick K as K < (p-1) * (q-1) (=Totient (p,q))  and GCD(K, Totient)  = 1
    K = myRsa.MyDefineK(totient)
    #K = 41
    #Compute k as k*K = 1 mod (Totien) i.e. k as multiplicative inverse of K
    k = myRsa.MyModInv(K, totient)

    print("*** Intialized RSA with arguments ***\n")
    print("p, q, N,  totient \n", p, q, N, totient)
    print("Chose K, k\n", K, k)

    clear_message = input("Type your message in : \n")
    clear_hexcodes = [ ord(item) for item in clear_message]
    print ("CLEAR", clear_hexcodes)
    
    #Encrypt with private key
    crypted_hexcodes = [ myRsa.MyApplyTransfo(item, N, K) for item in clear_hexcodes]
    print ("ENCRYPTED", crypted_hexcodes)

    #Decrypt with public key
    decrypted_hexcodes = [ int(myRsa.MyApplyTransfo(item, N, k)) for item in crypted_hexcodes]
    print ("DECRYPTED", decrypted_hexcodes)
    
    decrypted_message = [ chr(item) for item in decrypted_hexcodes]
    print ("DECRYPTED MESSAGE", decrypted_message)


main()