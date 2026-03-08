import random;import requests;import time;import os;from console import log

checked=0;valid=0;invalid=0;balanced=0;proxies_list=[];proxy_index=0

def load_words():
    with open('english.txt','r') as f:return [w.strip() for w in f.readlines() if w.strip()]

def load_proxies():
    global proxies_list
    try:
        with open('proxies.txt','r') as f:
            for line in f:
                line=line.strip()
                if line and '@' in line:
                    user_pass,host_port=line.split('@')
                    proxies_list.append({"http":f"http://{user_pass}@{host_port}","https":f"http://{user_pass}@{host_port}"})
        return len(proxies_list)
    except:
        return 0

def get_proxy():
    global proxy_index
    if not proxies_list:return None
    proxy=proxies_list[proxy_index]
    proxy_index=(proxy_index+1)%len(proxies_list)
    return proxy

def generate_mnemonic(words,count=12):
    return random.sample(words,count)

def derive_ltc_addresses(mnemonic_str):
    try:
        from mnemonic import Mnemonic;import hashlib;import hmac;import base58
        mnemo=Mnemonic("english")
        if not mnemo.check(mnemonic_str):return None
        def sha256(data):return hashlib.sha256(data).digest()
        def ripemd160(data):return hashlib.new('ripemd160',data).digest()
        def derive_key(seed,path):
            parts=[int(p.replace("'",""))|0x80000000 if "'" in p else int(p) for p in path.split("/")[1:]]
            key,chain=hmac.new(b"Bitcoin seed",seed,hashlib.sha512).digest()[:32],hmac.new(b"Bitcoin seed",seed,hashlib.sha512).digest()[32:]
            for index in parts:
                data=b'\x00'+key+index.to_bytes(4,'big')
                I=hmac.new(chain,data,hashlib.sha512).digest()
                key,chain=I[:32],I[32:]
            return key
        def pubkey_from_privkey(key):
            import ecdsa;sk=ecdsa.SigningKey.from_string(key,curve=ecdsa.SECP256k1);return b'\x02'+sk.get_verifying_key().to_string()[:32] if sk.get_verifying_key().to_string()[63]%2==0 else b'\x03'+sk.get_verifying_key().to_string()[:32]
        def addr_from_pubkey(pubkey,prefix):
            hash160=ripemd160(sha256(pubkey));return base58.b58encode_check(prefix+hash160).decode()
        seed=mnemo.to_seed(mnemonic_str);addresses=[]
        for i in range(20):
            for path_base,prefix in [("m/84'/2'/0'/0",b'\x30'),("m/44'/2'/0'/0",b'\x30')]:
                try:
                    key=derive_key(seed,f"{path_base}/{i}");pubkey=pubkey_from_privkey(key);addresses.append(addr_from_pubkey(pubkey,prefix))
                except:pass
        return addresses if addresses else None
    except ImportError:
        log.error("Missing libraries","Install: pip install mnemonic ecdsa base58");return None
    except:
        return None

def check_balance(address,proxy):
    try:
        url=f"https://api.blockcypher.com/v1/ltc/main/addrs/{address}/balance"
        resp=requests.get(url,proxies=proxy,timeout=15)
        if resp.status_code==200:
            data=resp.json()
            if "error" in data:return None
            return data.get("final_balance",0)
        return None
    except:
        return None

def check_balances(addresses,mnemonic_str):
    global valid,invalid,balanced
    if not addresses:
        invalid+=1;log.failed("Check Failed","Invalid mnemonic or derivation error");return False
    first_addr=addresses[0];log.info("Fetched Address",first_addr)
    proxy=get_proxy();total_bal=0;addr_checked=False
    for addr in addresses[:5]:
        bal=check_balance(addr,proxy)
        if bal is None:continue
        addr_checked=True
        if bal>0:total_bal+=bal
        if total_bal>0:break
    if not addr_checked:
        invalid+=1;log.failed("Check Failed","API error or invalid address");return False
    valid+=1
    if total_bal>0:
        balanced+=1
        log.success("Checked Address",f"Balance: {total_bal/100000000:.8f} LTC")
        os.makedirs("output",exist_ok=True)
        with open("output/balanced.txt","a") as f:f.write(f"{mnemonic_str} | Balance: {total_bal/100000000:.8f} LTC | Address: {first_addr}\n")
        with open("output/valid.txt","a") as f:f.write(f"{mnemonic_str}\n")
        return True
    else:
        log.info("Checked Address","Balance: 0 LTC")
        os.makedirs("output",exist_ok=True)
        with open("output/valid.txt","a") as f:f.write(f"{mnemonic_str}\n")
        return False

def update_title(batch):
    title=f"Crypto Cracker by @NoTinyxd - Batch {batch} - Checked {checked} - Valid {valid} - Invalid {invalid} - Balanced {balanced}"
    if os.name=="nt":os.system(f'title {title}')
    else:print(f"\033]0;{title}\007",end='',flush=True)

def main():
    global checked,invalid
    log.clear()
    words=load_words();log.info(f"Loaded {len(words)} words")
    proxy_count=load_proxies()
    if proxy_count>0:log.info(f"Loaded {proxy_count} proxies")
    else:log.warning("No proxies loaded, using direct connection")
    count=log.input("How many to generate and check? (0 for unlimited): ")
    try:
        limit=int(count)
    except:
        limit=1
    batch=1;iteration=0
    while True:
        if limit>0 and iteration>=limit:break
        update_title(batch)
        mnemonic_list=generate_mnemonic(words);mnemonic_str=" ".join(mnemonic_list)
        log.success("Genned Phrase",mnemonic_str)
        addresses=derive_ltc_addresses(mnemonic_str)
        if addresses:check_balances(addresses,mnemonic_str)
        else:invalid+=1;log.failed("Invalid Mnemonic","Checksum failed")
        checked+=1;iteration+=1;batch+=1
        time.sleep(0.5)

if __name__=="__main__":main()