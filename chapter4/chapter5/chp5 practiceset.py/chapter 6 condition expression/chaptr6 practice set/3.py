p1="donate money"
p2="help"
p3="buy u a ferari"
message =input("enter ur comment:")
if((p1 in message) or (p2 in message) or (p3 in message)):
    print("this is a scam:")
else:
    print("not a scam:")