from ftplib import FTP

HOST = "test.rebex.net"
USER = "demo"
PASS = "password"
REMOTE_DIRECTORY = '/pub/example'
OUTPUT_FILENAME = 'remote_filenames.txt'


with FTP(HOST, timeout=15) as ftp:
    ftp.login(USER, PASS)
    print("PWD:", ftp.pwd()) #present working directory
    ftp.cwd("/pub/example")
    with open("readme_ftp.txt", "wb") as out:
        ftp.retrbinary("RETR readme.txt", out.write)
    print("Downloaded readme_ftp.txt")

try:
    with FTP(HOST) as ftp:
        ftp.login(user=USER, passwd=PASS)
        ftp.cwd(REMOTE_DIRECTORY)

        with open(OUTPUT_FILENAME, 'w') as f:
            filenames = ftp.nlst()  # Get list of filenames
            for filename in filenames:
                f.write(filename + '\n')
        print(f"Filenames from '{REMOTE_DIRECTORY}' written to '{OUTPUT_FILENAME}' successfully.")

except Exception as e:
    print(f"An error occurred: {e}")