#display cpu percentage
import psutil
print(psutil.cpu_percent())

#memory info(total memory, available, used)
import psutil
print(psutil.virtual_memory())

#display process info
import psutil
print(psutil.pids())
print(psutil.process_iter())

#display disk partition
import psutil
print(psutil.disk_partitions(all=False))

#display platform details
import platform
print(platform.system())
print(platform.python_version())

import socket
print(socket.gethostname())


#display network statistics
