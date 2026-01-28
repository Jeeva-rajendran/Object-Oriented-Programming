class Bank:
    bank_name="ICICI"
    branch="Btm"
    ifsc_code="ICICI9098"
    def __init__(self,acc_name,acc_bal,acc_no):
        self.Acc_name=acc_name
        self.Acc_bal=acc_bal
        self.Acc_no=acc_no
    def acc_details(self):
        print(f"Bank Name : {self.bank_name}\nBranch Name : {self.branch}\nIFSC Code : {self.ifsc_code}\nAccount Name : {self.Acc_name}\nAccount Balance : {self.Acc_bal}\nAccount Number : {self.Acc_no}")

a1=Bank("Sundar",10000,234567)
a1.acc_details()
print()
a2=Bank("Sundari",9000,344567)
a2.acc_details()

        