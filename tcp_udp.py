app = input("Enter application type: ")

if app == "web":
    print("Recommended protocol: TCP")

elif app == "dns":
    print("Recommended protocol: UDP")

elif app == "video":
    print("Recommended protocol: UDP")

else:
    print("Unknown application")