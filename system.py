import psutil 
cpu_percent = psutil.cpu_percent(interval=1, percpu= True)

physical_cores = psutil.cpu_count(logical=False)
logical_cores = psutil.cpu_count(logical=True)


def get_cpu_percent():

    for i, val in enumerate(cpu_percent):
        return f"Core {i}: {val}%"


def get_cpu_cores():
    return f"Physical cores: {physical_cores}\nLogical cores: {logical_cores}"

def get_free_memory():
    mem = psutil.virtual_memory()
    return f"Total memory: {mem.total / (1024**3):.2f} GB\nAvailable memory: {mem.available / (1024**3):.2f} GB\nUsed memory: {mem.used / (1024**3):.2f} GB\nMemory usage: {mem.percent}%"

def get_disk_usage():
    disk = psutil.disk_usage('/')

    return f"Total disk space: {disk.total / (1024**3):.2f} GB\nUsed disk space: {disk.used / (1024**3):.2f} GB\nFree disk space: {disk.free / (1024**3):.2f} GB\nDisk usage: {disk.percent}%"
