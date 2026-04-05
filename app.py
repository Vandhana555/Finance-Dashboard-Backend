from flask import Flask,request,jsonify
application=Flask(__name__)
users=[]
transactions=[]
@application.route("/")
@application.route("/homepage")
def home():
    return "WELCOME TO HOME PAGE"
@application.route("/register",methods=["POST"])
def user_register():
    data=request.get_json()
    user={
        "full_name":data.get("full_name"),
        "email_id":data.get("email_id"),
        "role":data.get("role","viewer"),
        "status":"active"
    }
    users.append(user)
    return jsonify({
        "show":"REGISTERED SUCCESSFULLY",
        "data":user
  })
@application.route("/users",methods=["GET"])
def view_users():
    return jsonify({
        "users":users
    })
@application.route("/change_status",methods=["POST"])
def change_status():
    data=request.get_json()
    email=data.get("email_id")
    new_status=data.get("status")
    for u in users:
        if u["email_id"]==email:
            u["status"]=new_status
            return jsonify({
                "show":"Status Updated Successfully",
                "data":u
            })
    return jsonify({
        "error":"User Not Found"
    })
@application.route("/transactions",methods=["POST"])
def adding_trans():
    data=request.get_json()
    if not users:
        return jsonify({"users unavailable"})
    current_user=users[0]
    if current_user["status"]!="active":
        return jsonify({"user inactive"})
    if current_user["role"]=="viewer":
        return jsonify({"viewer cannot update anything"})
    transaction={
        "amount":data.get("amount"),
        "type":data.get("type"),
        "category":data.get("category"),
        "date":data.get("date"),
        "description":data.get("description")
    }
    transactions.append(transaction)
    return jsonify({
        "show":"Transaction Added Successfully",
        "data":transaction
    })
@application.route("/transactions",methods=["GET"])
def view_trans():
    return jsonify({
        "transactions":transactions
    })
@application.route("/update_transaction",methods=["POST"])
def update_trans():
    data=request.get_json()
    index=data.get("index")
    if index is None or index>=len(transactions):
        return jsonify({
            "show":"Wrong index"
        })
    if data.get("amount")is not None:
        transactions[index]["amount"]=data.get("amount")
    if data.get("type")is not None:
        transactions[index]["type"]=data.get("type")
    if data.get("category")is not None:
        transactions[index]["category"]=data.get("category")
    if data.get("date")is not None:
        transactions[index]["date"]=data.get("date")
    return jsonify({
        "show":"Transaction Updated",
        "data":transactions[index]
    })
@application.route("/delete_transaction",methods=["POST"])
def delete_trans():
    data=request.get_json()
    index=data.get("index")
    if index is None or index>=len(transactions):
        return jsonify({
            "show":"wrong index"
        })
    transactions.remove(transactions[index])
    return jsonify({
        "show":"Transaction Deleted"
    }) 
@application.route("/filter_transactions",methods=["GET"])
def filter_trans():
    trans_type=request.args.get("type")
    category=request.args.get("category")
    result=[]
    for i in transactions:
        if trans_type and i["type"]!=trans_type:
            continue
        if category and i["category"]!=category:
            continue
        result.append(i)
    return jsonify({
        "filtered_data":result
    })
@application.route("/search",methods=["GET"])
def search_trans():
    keyword=request.args.get("searchquery")
    result=[]
    for i in transactions:
        if keyword and(keyword.lower() in str(i).lower()):
            result.append(i)
    return jsonify({
        "search_result":result
    })
@application.route("/summary",methods=["GET"])
def summary():
    total_income=0
    total_expense=0
    for i in transactions:
        if i["type"]=="income":
            total_income=total_income+i["amount"]
        elif i["type"]=="expense":
            total_expense=total_expense+i["amount"]
    Balance=total_income-total_expense
    return jsonify({
        "Total_Income":total_income,
        "Total_Expense":total_expense,
        "Balance":Balance
    })
if __name__=="__main__":
    application.run(debug=True)