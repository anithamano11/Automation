#Write a basic Python script that checks the availability of a list of IP addresses.
import json
import netmiko
from ncclient.manager import connect_ssh

device ={'ip' :'192.168.12.20',
         'username':'admin',
         'password':'password',
         'port':22}
ssh = connect_ssh(**device)
cmd = ssh.send["ip -br a"]
output= ( "output.txt")
with open ( output.txt) as f :
    res = json.load(f)
    expected = 'Error'
    for ch in res :
        if ch == 'Error':
            with open("error.txt" ,'r') as err :
                print(err)
print("cmd")
