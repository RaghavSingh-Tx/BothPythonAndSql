class transaction:
    def __init__(self,id,user_id,amount,type):
        self.id=id
        self.user_id=user_id
        self.amount=amount
        self.type=type

class TransactionAnalyser:
    def filter_transactions(self,transactions,min_amount=0,txn_type=None):
        new_transaction_list=list(transactions)
        new_transaction_list=list(filter(lambda x: x.amount >=min_amount and x.type==txn_type, transactions))
        return new_transaction_list



class Emptylist(Exception):
    pass
class MissingKeys(Exception):
    pass

class BalanceCalculation:
    def __init__(self,account,initial_balance=0):
        self.account=account
        self.balance=initial_balance
        self.transaction=[]

    def credited(self,amount):
        self.balance+=amount
        self.transaction.append({
            f"{self.account}":amount
        })
    def debit(self,amount):
        self.balance-=amount
        self.transaction.append({
            f"{self.account}":f"-{amount}"
        })
    def get_transactions(self):
        return print(self.transaction)


transactions=[transaction("T1","U1",500,"credit"),transaction("T2","U2",500,"debit"),transaction("T3","U3",500,"credit")]
analytic=TransactionAnalyser()
listNew=analytic.filter_transactions(transactions,100,"credit")
for i in listNew:
    print(i.id,i.user_id,i.amount,i.type)

