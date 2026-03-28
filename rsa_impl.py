#!/usr/bin/env python3
"""Pure Python RSA (small key for demo)."""
import secrets,sys,math
def is_prime(n,k=20):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    d,r=n-1,0
    while d%2==0: d//=2;r+=1
    for _ in range(k):
        a=secrets.randbelow(n-3)+2; x=pow(a,d,n)
        if x==1 or x==n-1: continue
        for _ in range(r-1):
            x=pow(x,2,n)
            if x==n-1: break
        else: return False
    return True
def gen_prime(bits):
    while True:
        n=secrets.randbits(bits)|1|(1<<(bits-1))
        if is_prime(n): return n
def keygen(bits=512):
    p,q=gen_prime(bits//2),gen_prime(bits//2)
    n=p*q; phi=(p-1)*(q-1); e=65537; d=pow(e,-1,phi)
    return (n,e),(n,d)
def encrypt(m,pub): return pow(m,pub[1],pub[0])
def decrypt(c,priv): return pow(c,priv[1],priv[0])
if __name__=="__main__":
    pub,priv=keygen(512)
    msg=42; ct=encrypt(msg,pub); pt=decrypt(ct,priv)
    assert pt==msg; print(f"RSA-512 OK: {msg} -> {ct} -> {pt}")
    text=b"Hello RSA!"
    m=int.from_bytes(text,"big"); ct=encrypt(m,pub); pt=decrypt(ct,priv)
    assert pt.to_bytes(len(text),"big")==text; print(f"Text: {text.decode()} -> encrypted -> decrypted OK")
