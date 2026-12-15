import shutil,sys
def space():
    mem=next(int(l.split()[1]) for l in open("/proc/meminfo") if l.startswith("MemAvailable"))/1024
    return shutil.disk_usage("/").free/2**30, mem
def check():
    d,m=space()
    if d<15 or m<800: sys.exit(f"STOP: low space (disk {d:.1f} GB, memory {m:.0f} MB)")
    return f"disk {d:.1f} GB, mem {m:.0f} MB"
