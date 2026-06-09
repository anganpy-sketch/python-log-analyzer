success=0
failed=0
failed_ip={}

with open("log2.txt" , "r") as file :
	for line in file:
		if "SUCCESS" in line:
			success+=1
		if "FAILED" in line:
			failed+=1
			splitlist=line.split("IP=")
			if splitlist[1].strip() not in failed_ip.keys():
				failed_ip[splitlist[1].strip()]=1
			else:
				if splitlist[1].strip() in failed_ip.keys():
					failed_ip[splitlist[1].strip()]+=1
			
			
print("success:",success)
print("failed:",failed)
print(failed_ip)
for ip in failed_ip.keys():
    if failed_ip[ip] >= 3:
        print(f"WARNING: {ip} failed {failed_ip[ip]} times")
