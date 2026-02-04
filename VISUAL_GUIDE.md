# 🎬 VertexBank - Visual User Guide

## 🏠 Page Flow Diagram

```
                        ┌─────────────────┐
                        │   Start Here    │
                        │  http://5000    │
                        └────────┬────────┘
                                 │
                    ┌────────────┼────────────┐
                    │                         │
              ┌─────▼──────┐          ┌──────▼────────┐
              │  Login     │          │  Sign Up      │
              │  Page      │          │  Page         │
              └────┬───────┘          └───────┬───────┘
                   │                          │
                   │                    [Create Account]
                   │                          │
                   │ [Valid Creds]      ┌─────▼────────┐
                   │                    │  Back to     │
                   ▼                    │  Login       │
            ┌──────────────┐            └──────────────┘
            │  Dashboard   │
            │  ✓ Welcome   │
            │  ✓ Balance   │
            │  ✓ Accounts  │
            └──────┬───────┘
                   │
        ┌──────────┼──────────┬──────────┬──────────┐
        │          │          │          │          │
        ▼          ▼          ▼          ▼          ▼
    ┌────────┐ ┌────────┐ ┌────────┐ ┌───────┐ ┌─────────┐
    │Accounts│ │Transfer│ │Deposit │ │Withdraw│ │ Profile │
    └────────┘ └────────┘ └────────┘ └───────┘ └─────────┘
        │          │          │          │          │
        │          │          │          │          │
    [Details]  [Select]   [Amount]   [Amount]   [Settings]
        │       [From/To]     │          │          │
        │          │          │          │          │
        ▼          ▼          ▼          ▼          │
    ┌──────┐    [Confirm]  [Confirm]  [Confirm]   │
    │Trans │      │          │          │          │
    │History│      ▼          ▼          ▼          │
    └──────┘   ┌──────────────────────────────┐   │
               │  Success Page                │   │
               │  ✓ Confirmation Details      │   │
               │  ✓ New Balances              │   │
               └──────────┬───────────────────┘   │
                          │                        │
                    [Return to Dashboard]         │
                          │                        │
                          └────────────┬───────────┘
                                       │
                           ┌───────────▼──────────┐
                           │    Dashboard        │
                           │  (Updated)          │
                           └───────────┬──────────┘
                                       │
                              [Logout Button]
                                       │
                           ┌───────────▼──────────┐
                           │   Back to Login     │
                           │   Session Cleared   │
                           └────────────────────┘
```

---

## 📋 Feature Tree

```
VertexBank
│
├── 🔐 Authentication
│   ├── Sign Up
│   │   ├── Username Input (min 3 chars)
│   │   ├── Email Input (format validation)
│   │   ├── Password Input (min 6 chars)
│   │   ├── Confirm Password
│   │   └── Submit Button
│   │
│   ├── Login
│   │   ├── Username Input
│   │   ├── Password Input
│   │   ├── Submit Button
│   │   └── Flash Messages
│   │
│   └── Logout
│       ├── Clear Session
│       ├── Show Message
│       └── Redirect to Login
│
├── 💳 Banking Dashboard
│   ├── Welcome Message
│   ├── Total Balance Display
│   ├── Quick Action Buttons
│   │   ├── Transfer
│   │   ├── Deposit
│   │   ├── Withdraw
│   │   └── View Accounts
│   └── Account Cards (3 types)
│       ├── Checking
│       ├── Savings
│       └── Investment
│
├── 📊 Accounts Management
│   ├── All Accounts Page
│   │   ├── Account Cards
│   │   ├── Balances
│   │   └── Action Links
│   │
│   └── Account Details
│       ├── Account Info
│       ├── Current Balance
│       ├── Transaction History
│       └── Action Buttons
│
├── 💸 Money Transfer
│   ├── From Account Selection
│   ├── To Account Selection
│   ├── Amount Input
│   ├── Validation
│   │   ├── Positive Amount
│   │   ├── Sufficient Balance
│   │   └── Valid Accounts
│   └── Confirmation Page
│
├── 💰 Deposits
│   ├── Account Selection
│   ├── Amount Input
│   ├── Deposit Processing
│   └── Confirmation
│
├── 🏧 Withdrawals
│   ├── Account Selection
│   ├── Amount Input
│   ├── Balance Validation
│   └── Confirmation
│
├── 📝 Transaction Management
│   ├── View History
│   ├── Transaction Details
│   │   ├── Type (Deposit/Withdrawal/Transfer)
│   │   ├── Amount
│   │   ├── Account
│   │   ├── Description
│   │   └── Timestamp
│   └── Sort (Reverse Chronological)
│
└── 👤 Profile & Settings
    ├── User Information
    │   ├── Username
    │   ├── Email
    │   └── Member Since
    ├── Profile Actions
    │   └── Logout Button
    └── Security
        └── Session Management
```

---

## 🎨 Color Scheme

```
┌─────────────────────────────────────┐
│    Primary Colors                   │
├─────────────────────────────────────┤
│ ■ Main Purple:    #667eea          │
│ ■ Secondary:      #764ba2          │
│ ■ Accent Gold:    #ffd166          │
│                                     │
│    Background Colors                │
│ ■ Gradient BG:    #667eea→#764ba2  │
│ ■ Card BG:        White (#ffffff)  │
│ ■ Input BG:       #f7fafc          │
│                                     │
│    Alert Colors                     │
│ ■ Success:        #d4edda (green)  │
│ ■ Error:          #f8d7da (red)    │
│ ■ Info:           #d1ecf1 (blue)   │
│                                     │
│    Text Colors                      │
│ ■ Primary Text:   #2d3748 (dark)   │
│ ■ Secondary:      #718096 (gray)   │
│ ■ Light Text:     #a0aec0 (light)  │
│ ■ Header Text:    White            │
└─────────────────────────────────────┘
```

---

## 📱 Screen Examples

### Login Page Layout
```
┌───────────────────────────────────────┐
│  🏦 VertexBank                        │
├───────────────────────────────────────┤
│                                       │
│         Welcome Back                  │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │  [Flash Message if any]         │ │
│  └─────────────────────────────────┘ │
│                                       │
│  Label: Username                      │
│  ┌─────────────────────────────────┐ │
│  │  [username input field]         │ │
│  └─────────────────────────────────┘ │
│                                       │
│  Label: Password                      │
│  ┌─────────────────────────────────┐ │
│  │  [password input field]         │ │
│  └─────────────────────────────────┘ │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │      LOGIN BUTTON               │ │
│  └─────────────────────────────────┘ │
│                                       │
│  Don't have account? Sign up here    │
│                                       │
└───────────────────────────────────────┘
```

### Dashboard Layout
```
┌───────────────────────────────────────────────┐
│ 🏦 VertexBank [Dashboard][Accounts][Profile] │
├───────────────────────────────────────────────┤
│                                               │
│  Welcome, Username! 👋                        │
│  Manage your accounts and transactions        │
│                                               │
│  ┌─────────────────────────────────────────┐ │
│  │      Total Balance: ₹30,000              │ │
│  └─────────────────────────────────────────┘ │
│                                               │
│  [Transfer] [Deposit] [Withdraw] [Accounts]  │
│                                               │
│  Your Accounts                                │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐    │
│  │Checking  │ │Savings   │ │Investment│    │
│  │₹5,000    │ │₹10,000   │ │₹15,000   │    │
│  │Details→  │ │Details→  │ │Details→  │    │
│  └──────────┘ └──────────┘ └──────────┘    │
│                                               │
│  [⚙️ Profile Settings]                        │
│                                               │
└───────────────────────────────────────────────┘
```

### Transfer Form Layout
```
┌───────────────────────────────────────┐
│  Transfer Between Accounts            │
├───────────────────────────────────────┤
│                                       │
│  From Account                         │
│  ┌─────────────────────────────────┐ │
│  │  [Dropdown: Checking/Savings...] │ │
│  └─────────────────────────────────┘ │
│                                       │
│  To Account                           │
│  ┌─────────────────────────────────┐ │
│  │  [Dropdown: Checking/Savings...] │ │
│  └─────────────────────────────────┘ │
│                                       │
│  Amount (₹)                           │
│  ┌─────────────────────────────────┐ │
│  │  [1000]                         │ │
│  └─────────────────────────────────┘ │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │  COMPLETE TRANSFER              │ │
│  └─────────────────────────────────┘ │
│                                       │
│  ← Back to Dashboard                  │
│                                       │
└───────────────────────────────────────┘
```

### Success Page Layout
```
┌───────────────────────────────────────┐
│  Transfer Successful!                 │
├───────────────────────────────────────┤
│                                       │
│           ✓  (large checkmark)       │
│                                       │
│     Transfer Successful!               │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │ From Account: checking          │ │
│  │ To Account: savings             │ │
│  │ Amount: ₹1,000                  │ │
│  └─────────────────────────────────┘ │
│                                       │
│  [Return to Dashboard] [View Accounts]│
│                                       │
└───────────────────────────────────────┘
```

---

## 🔄 State Transitions

### User States
```
┌──────────┐
│ Anonymous│ ──[Sign Up]──→ ┌──────────────┐
└──────────┘                │ Registered   │
     │                      │ (Not logged) │
     │                      └──────┬───────┘
     │                             │
     └────────[Login]──→ ┌─────────▼────────┐
                        │ Authenticated    │
                        │ (Logged In)      │
                        │                  │
                        └─────────┬────────┘
                                  │
                          [Logout]│
                                  │
                        ┌─────────▼────────┐
                        │ Anonymous Again  │
                        │ (Session Cleared)│
                        └──────────────────┘
```

### Data States
```
Before Login          After Signup         After Login
┌──────────────┐     ┌──────────────┐    ┌──────────────┐
│ users.json   │────→│ users.json   │    │ users.json   │
│ (empty)      │     │ +new user    │    │ (unchanged)  │
└──────────────┘     └──────────────┘    └──────────────┘

After First Login
┌──────────────┐     ┌──────────────┐
│ accounts.json│────→│ (auto-create)│
│ (empty)      │     │ 3 accounts   │
└──────────────┘     └──────────────┘

First Transaction
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ accounts.json│────→│ (update)     │     │transactions  │
│ (unchanged)  │     │ balances     │────→│ .json        │
└──────────────┘     └──────────────┘     │ +transaction │
                                          └──────────────┘
```

---

## ⏱️ Typical User Session Timeline

```
Time  | Action                    | Page           | State
------|---------------------------|----------------|----------
10:00 | Visit site                | Login Page     | Anonymous
10:02 | Click Sign Up             | Signup Page    | Anonymous
10:05 | Complete signup           | Login Page     | Registered
      | [Success message]         |                |
10:06 | Enter login creds         | Dashboard      | Logged In
      | [Welcome message]         |                |
10:07 | View Accounts             | Accounts Page  | Logged In
10:09 | View Account Details      | Account Detail | Logged In
10:10 | Click Transfer            | Transfer Form  | Logged In
10:12 | Complete Transfer         | Success Page   | Logged In
      | [Confirmation shown]      |                |
10:13 | Return to Dashboard       | Dashboard      | Logged In
      | [Updated balances]        |                |
10:15 | View Profile              | Profile Page   | Logged In
10:16 | Click Logout              | Login Page     | Anonymous
      | [Goodbye message]         |                |
```

---

## 🎯 Key User Interactions

### Form Submission Flow
```
User fills form → Validates input → Submits → 
Backend validates → Process request → 
Flash message → Redirect to result page → Show success/error
```

### Navigation Flow
```
User clicks link → Check if logged in → 
If not logged in: Redirect to login → 
If logged in: Load page → Display data
```

### Transaction Flow
```
1. Select account(s)
2. Enter amount
3. Validate (balance, amount > 0)
4. Process transaction
5. Update balance
6. Record transaction
7. Show confirmation
8. Redirect to dashboard
```

---

## 📊 Data Flow Diagram

```
User Input
   │
   ▼
HTML Form (login/signup/transfer/etc)
   │
   ▼
Flask Route Handler
   │
   ├─→ Validate Input
   │   ├─→ If invalid: Flash error message
   │   └─→ If valid: Continue
   │
   ├─→ Check/Process Data
   │   ├─→ Load from JSON
   │   ├─→ Update/Create data
   │   └─→ Save to JSON
   │
   └─→ Flash Success Message & Redirect
       │
       ▼
      Next Page
       │
       ▼
    User Sees Result
```

---

## ✅ Checklist for First-Time Users

- [ ] App is running on http://127.0.0.1:5000
- [ ] Login page loads correctly
- [ ] Created account with valid credentials
- [ ] Successfully logged in
- [ ] See welcome message on dashboard
- [ ] See all 3 accounts with starting balances
- [ ] Can transfer money between accounts
- [ ] Can make a deposit
- [ ] Can make a withdrawal
- [ ] Transaction history shows all actions
- [ ] Can view profile information
- [ ] Can logout successfully
- [ ] Can login again with same credentials
- [ ] Previous data is intact

---

**This visual guide helps understand VertexBank's architecture and user flows!**

🎉 Happy Banking! 🏦

