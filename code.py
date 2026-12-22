import os, requests, ctypes, time
from pathlib import Path
from colorama import *

init()

REPO="evangelions/Apex-Settings"
BASE="https://raw.githubusercontent.com/%s/main"%REPO

ALL=["settings.cfg","videoconfig.txt","voice_volumes.dat"]
NOSET=["videoconfig.txt","voice_volumes.dat"]
PROF=["profile.cfg","steam_autocloud.vdf"]
STEAM={"src":"autoexec.cfg","dst":"C:/Program Files (x86)/Steam/steamapps/common/Apex Legends/cfg/autoexec.cfg"}

def admin():
    try: return ctypes.windll.shell32.IsUserAnAdmin()
    except: return False

def gurl(p):
    return "%s/%s"%(BASE,p)

def dl(u,d):
    try:
        os.makedirs(os.path.dirname(d),exist_ok=True)
        r=requests.get(u,timeout=10,verify=True)
        r.raise_for_status()
        open(d,"wb").write(r.content)
        return True
    except Exception as e:
        print("Error while downloading %s: %s"%(u,e))
        return False

def dldir(files,src,dst):
    for f in files:
        if dl(gurl("%s/%s"%(src,f)),os.path.join(dst,f)):
            print("  ✓ %s success"%f)
        else:
            print("  ✗ Failed %s"%f)

def dlsteam():
    if not admin():
        print("⚠️ NEED TO RUN AS ADMIN")
        return False
    return dl(gurl(STEAM["src"]),STEAM["dst"])

def main():
    user=os.getlogin()
    base=Path("C:/Users/%s/Saved Games/Respawn/Apex"%user)

    print("AUTO APEX SETTINGS")
    print("="*50)
    print(Fore.GREEN+"user detected: %s"%user+Style.RESET_ALL)
    print("detected (user): %s"%base)
    print("detected (Steam): %s"%STEAM["dst"])
    print("="*50)

    while True:
        r=input("\nDO YOU WANT THE KEYBIND OF V (if no only videosettings) ? (yes/no) : ").strip().lower()
        if r in ["yes","no"]: break
        print("Please enter 'yes' or 'no'.")

    os.makedirs(base,exist_ok=True)

    print("\nDownloading local folder...")
    dldir(ALL if r=="yes" else NOSET,"local",base/"local")

    print("\nDownloading profile folder...")
    dldir(PROF,"profile",base/"profile")

    print("\nDownloading Steam file...")
    dlsteam()

    print("\n"+"="*50)
    print("DOWNLOADED FILES")
    print("="*50)

    print("\nLocal files:")
    ld=base/"local"
    if ld.exists():
        for f in sorted(ld.glob("*")):
            print("  - %s"%f.name)

    print("\nProfile files:")
    pd=base/"profile"
    if pd.exists():
        for f in sorted(pd.glob("*")):
            print("  - %s"%f.name)

    print("\nSteam file:")
    print("  - autoexec.cfg -> %s"%STEAM["dst"])

    print("\n"+Fore.GREEN+"SUCCESS"+Style.RESET_ALL)
    print(Fore.YELLOW+"\nAuto-closing in 10 seconds..."+Style.RESET_ALL)
    time.sleep(10)

if __name__=="__main__":
    main()