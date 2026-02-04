from flask import Flask, render_template, request, redirect, url_for, session, flash
import json
import os
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'banking_secret_key_2026'
app.config['SESSION_COOKIE_SECURE'] = False
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Database files
USERS_FILE = 'users.json'
ACCOUNTS_FILE = 'accounts.json'
TRANSACTIONS_FILE = 'transactions.json'

# Load data from files
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def load_accounts():
    if os.path.exists(ACCOUNTS_FILE):
        with open(ACCOUNTS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_accounts(accounts):
    with open(ACCOUNTS_FILE, 'w') as f:
        json.dump(accounts, f, indent=4)

def load_transactions():
    if os.path.exists(TRANSACTIONS_FILE):
        with open(TRANSACTIONS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_transactions(transactions):
    with open(TRANSACTIONS_FILE, 'w') as f:
        json.dump(transactions, f, indent=4)

# Initialize user accounts
def init_user_accounts(username):
    accounts = load_accounts()
    if username not in accounts:
        accounts[username] = {
            'checking': {'balance': random.randint(1000, 10000), 'account_number': f'{username.upper()}CHK001', 'ifsc': 'VERTEX4520', 'bank_name': 'VertexBank'},
            'savings': {'balance': random.randint(5000, 20000), 'account_number': f'{username.upper()}SAV001', 'ifsc': 'VERTEX4520', 'bank_name': 'VertexBank'},
            'investment': {'balance': random.randint(10000, 30000), 'account_number': f'{username.upper()}INV001', 'ifsc': 'VERTEX4520', 'bank_name': 'VertexBank'}
        }
        save_accounts(accounts)

def init_user_transactions(username):
    transactions = load_transactions()
    if username not in transactions:
        transactions[username] = []
        save_transactions(transactions)

# Check if user is logged in
def is_logged_in():
    return 'username' in session

# Helper to add transaction record
def add_transaction(username, transaction_type, amount, account, description):
    transactions = load_transactions()
    if username not in transactions:
        transactions[username] = []
    
    transactions[username].append({
        'type': transaction_type,
        'amount': amount,
        'account': account,
        'description': description,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })
    save_transactions(transactions)

# ==================== AUTHENTICATION ====================

@app.route('/')
def login():
    if is_logged_in():
        return redirect(url_for('banking_dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')

    if not username or not password:
        flash('Please enter both username and password', 'error')
        return redirect(url_for('login'))

    users = load_users()

    if username in users and users[username]['password'] == password:
        session['username'] = username
        session.permanent = True
        init_user_accounts(username)
        init_user_transactions(username)
        flash(f'Welcome back, {username}! 👋', 'success')
        return redirect(url_for('banking_dashboard'))
    else:
        flash('Invalid username or password. Please try again.', 'error')
        return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        # Validation
        if not username:
            flash('Username is required', 'error')
            return redirect(url_for('signup'))
        
        if len(username) < 3:
            flash('Username must be at least 3 characters long', 'error')
            return redirect(url_for('signup'))
        
        if not email or '@' not in email:
            flash('Valid email address is required', 'error')
            return redirect(url_for('signup'))
        
        if not password:
            flash('Password is required', 'error')
            return redirect(url_for('signup'))
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return redirect(url_for('signup'))
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return redirect(url_for('signup'))

        users = load_users()

        if username in users:
            flash('Username already exists. Please choose another.', 'error')
            return redirect(url_for('signup'))

        users[username] = {
            'email': email,
            'password': password,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        save_users(users)
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('login'))

    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully. Goodbye!', 'success')
    return redirect(url_for('login'))

# ==================== BANKING DASHBOARD ====================

@app.route('/dashboard')
def banking_dashboard():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    accounts = load_accounts()
    user_accounts = accounts.get(username, {})
    
    total_balance = sum(acc['balance'] for acc in user_accounts.values())
    
    return render_template('banking_dashboard.html', 
                         accounts=user_accounts, 
                         total_balance=total_balance,
                         username=username)

# ==================== ACCOUNTS & TRANSACTIONS ====================

@app.route('/accounts')
def accounts():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    accounts_data = load_accounts()
    transactions_data = load_transactions()
    
    user_accounts = accounts_data.get(username, {})
    user_transactions = transactions_data.get(username, [])
    
    return render_template('accounts.html',
                         accounts=user_accounts,
                         transactions=user_transactions,
                         username=username)

@app.route('/account/<account_type>')
def view_account(account_type):
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    accounts_data = load_accounts()
    transactions_data = load_transactions()
    
    user_accounts = accounts_data.get(username, {})
    user_transactions = transactions_data.get(username, [])
    
    if account_type not in user_accounts:
        return "Account not found", 404
    
    account_data = user_accounts[account_type]
    account_transactions = [t for t in user_transactions if t['account'] == account_type]
    
    return render_template('account_detail.html',
                         account_type=account_type,
                         account=account_data,
                         transactions=account_transactions,
                         username=username)

# ==================== TRANSFER MONEY ====================

@app.route('/transfer', methods=['GET', 'POST'])
def transfer():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    accounts_data = load_accounts()
    user_accounts = accounts_data.get(username, {})
    
    if request.method == 'POST':
        from_account = request.form.get('from_account')
        transfer_type = request.form.get('transfer_type')
        amount = float(request.form.get('amount', 0))
        
        if from_account not in user_accounts:
            flash("Invalid from account")
            return redirect(url_for('transfer'))
        
        if transfer_type == 'internal':
            to_account = request.form.get('to_account')
            if not to_account or to_account not in user_accounts:
                flash("Invalid to account")
                return redirect(url_for('transfer'))
            recipient_username = username
            recipient_account = to_account
            recipient_accounts = user_accounts
        elif transfer_type == 'external':
            bank_name = request.form.get('bank_name')
            account_number = request.form.get('account_number')
            ifsc = request.form.get('ifsc')
            
            if not bank_name or not account_number or not ifsc:
                flash("All external transfer fields are required")
                return redirect(url_for('transfer'))
            
            # Find recipient account
            recipient_username = None
            recipient_account = None
            for user, accs in accounts_data.items():
                for acc_type, acc_data in accs.items():
                    if (acc_data.get('account_number') == account_number and
                        acc_data.get('ifsc') == ifsc and
                        acc_data.get('bank_name') == bank_name):
                        recipient_username = user
                        recipient_account = acc_type
                        break
                if recipient_username:
                    break
            
            if not recipient_username:
                flash("Recipient account not found. Please check the details.")
                return redirect(url_for('transfer'))
            
            recipient_accounts = accounts_data[recipient_username]
        else:
            flash("Invalid transfer type")
            return redirect(url_for('transfer'))
        
        if amount <= 0:
            flash("Amount must be greater than 0")
            return redirect(url_for('transfer'))
        
        if user_accounts[from_account]['balance'] < amount:
            flash("Insufficient balance")
            return redirect(url_for('transfer'))
        
        # Process transfer
        user_accounts[from_account]['balance'] -= amount
        recipient_accounts[recipient_account]['balance'] += amount
        
        save_accounts(accounts_data)
        
        # Record transactions
        if transfer_type == 'internal':
            add_transaction(username, 'Transfer Out', amount, from_account, 
                           f'Transfer to {recipient_account}')
            add_transaction(username, 'Transfer In', amount, recipient_account,
                           f'Transfer from {from_account}')
        else:
            add_transaction(username, 'Transfer Out', amount, from_account, 
                           f'Transfer to {recipient_username}_{recipient_account} ({bank_name})')
            add_transaction(recipient_username, 'Transfer In', amount, recipient_account,
                           f'Transfer from {username}_{from_account} ({user_accounts[from_account].get("bank_name", "VertexBank")})')
        
        return redirect(url_for('transfer_success', 
                               from_acc=from_account, 
                               to_acc=f"{recipient_username}_{recipient_account}", 
                               amt=amount))
    
    return render_template('transfer.html', accounts=user_accounts, username=username)

@app.route('/transfer-success')
def transfer_success():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    from_account = request.args.get('from_acc')
    to_account = request.args.get('to_acc')
    amount = request.args.get('amt')
    
    return render_template('transfer_success.html',
                         from_account=from_account,
                         to_account=to_account,
                         amount=amount,
                         username=session['username'])

# ==================== DEPOSITS & WITHDRAWALS ====================

@app.route('/deposit', methods=['GET', 'POST'])
def deposit():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    accounts_data = load_accounts()
    user_accounts = accounts_data.get(username, {})
    
    if request.method == 'POST':
        account = request.form.get('account')
        amount = float(request.form.get('amount', 0))
        
        if account not in user_accounts:
            return "Invalid account"
        
        if amount <= 0:
            return "Amount must be greater than 0"
        
        user_accounts[account]['balance'] += amount
        save_accounts(accounts_data)
        add_transaction(username, 'Deposit', amount, account, 'Cash deposit')
        
        return redirect(url_for('transaction_confirmation', 
                               trans_type='Deposit', 
                               account=account, 
                               amount=amount))
    
    return render_template('deposit.html', accounts=user_accounts, username=username)

@app.route('/withdraw', methods=['GET', 'POST'])
def withdraw():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    accounts_data = load_accounts()
    user_accounts = accounts_data.get(username, {})
    
    if request.method == 'POST':
        account = request.form.get('account')
        amount = float(request.form.get('amount', 0))
        
        if account not in user_accounts:
            return "Invalid account"
        
        if amount <= 0:
            return "Amount must be greater than 0"
        
        if user_accounts[account]['balance'] < amount:
            return "Insufficient balance"
        
        user_accounts[account]['balance'] -= amount
        save_accounts(accounts_data)
        add_transaction(username, 'Withdrawal', amount, account, 'Cash withdrawal')
        
        return redirect(url_for('transaction_confirmation',
                               trans_type='Withdrawal',
                               account=account,
                               amount=amount))
    
    return render_template('withdraw.html', accounts=user_accounts, username=username)

@app.route('/transaction-confirmation')
def transaction_confirmation():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    trans_type = request.args.get('trans_type')
    account = request.args.get('account')
    amount = request.args.get('amount')
    
    return render_template('transaction_confirmation.html',
                         trans_type=trans_type,
                         account=account,
                         amount=amount,
                         username=session['username'])

# ==================== SETTINGS & PROFILE ====================

@app.route('/profile')
def profile():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    username = session['username']
    users = load_users()
    user_data = users.get(username, {})
    
    return render_template('profile.html',
                         username=username,
                         email=user_data.get('email', 'N/A'))

# ==================== FILE UPLOAD ================== 

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if not is_logged_in():
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        file = request.files['file']
        if file:
            file.save("uploaded_data.csv")
            return "File uploaded successfully"
    
    return render_template('upload.html', username=session['username'])

if __name__ == '__main__':
    app.run(debug=True)
