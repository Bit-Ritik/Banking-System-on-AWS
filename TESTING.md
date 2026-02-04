# ✅VertexBank Testing Checklist

## Authentication Tests

### Sign Up Tests
- [ ] Can navigate to signup page (`/signup`)
- [ ] Username validation works (min 3 chars)
- [ ] Email validation works (requires @ symbol)
- [ ] Password validation works (min 6 chars)
- [ ] Password confirmation matching works
- [ ] Can't signup with duplicate username
- [ ] Success message displays after signup
- [ ] Redirects to login page after signup
- [ ] Form shows validation error messages

### Login Tests
- [ ] Can navigate to login page (`/`)
- [ ] Can login with correct credentials
- [ ] Welcome message displays after login
- [ ] Can't login with wrong password
- [ ] Error message displays for invalid credentials
- [ ] Can't login with non-existent username
- [ ] Redirects to dashboard after login
- [ ] Session is created after login
- [ ] Navigation shows logged-in options

### Logout Tests
- [ ] Can click logout button
- [ ] Logout message displays
- [ ] Session is cleared
- [ ] Redirects to login page
- [ ] Can't access dashboard after logout
- [ ] Navigation shows public options (Login/Signup)

---

## Banking Feature Tests

### Dashboard Tests
- [ ] Dashboard loads after login (`/dashboard`)
- [ ] Total balance displays correctly
- [ ] All 3 accounts show (Checking, Savings, Investment)
- [ ] Quick action buttons visible (Transfer, Deposit, Withdraw, Accounts)
- [ ] Account cards show correct balances
- [ ] Welcome message shows username
- [ ] Profile link is accessible

### Accounts List Tests
- [ ] All accounts page loads (`/accounts`)
- [ ] Shows all 3 account types
- [ ] Correct balances display
- [ ] Account numbers display
- [ ] View Details links work
- [ ] Action links visible (Transfer, Deposit, Withdraw)

### Account Details Tests
- [ ] Individual account page loads (`/account/<type>`)
- [ ] Correct account balance displays
- [ ] Account number displays
- [ ] Transaction history shows
- [ ] Transactions show in reverse order (newest first)
- [ ] Transaction details accurate (type, amount, description, time)
- [ ] Action links available (Transfer, Deposit, Withdraw)

### Transfer Tests
- [ ] Transfer page loads (`/transfer`)
- [ ] Can select from and to accounts
- [ ] Can enter amount
- [ ] Can't transfer more than balance
- [ ] Transfer completes successfully
- [ ] Balances update correctly
- [ ] Transaction recorded in both accounts
- [ ] Success page shows confirmation
- [ ] Can return to dashboard from success page

### Deposit Tests
- [ ] Deposit page loads (`/deposit`)
- [ ] Can select account
- [ ] Can enter deposit amount
- [ ] Deposit completes successfully
- [ ] Balance increases by deposit amount
- [ ] Transaction recorded with type "Deposit"
- [ ] Success page shows confirmation
- [ ] Can continue to accounts

### Withdraw Tests
- [ ] Withdraw page loads (`/withdraw`)
- [ ] Can select account
- [ ] Can enter withdrawal amount
- [ ] Can't withdraw more than balance
- [ ] Withdrawal completes successfully
- [ ] Balance decreases by withdrawal amount
- [ ] Transaction recorded with type "Withdrawal"
- [ ] Success page shows confirmation
- [ ] Error message for insufficient balance

### Profile Tests
- [ ] Profile page loads (`/profile`)
- [ ] Username displays correctly
- [ ] Email displays correctly
- [ ] Member since date shows
- [ ] Logout button accessible
- [ ] Can click logout from profile

---

## Security Tests

### Session Security
- [ ] Can't access dashboard without login
- [ ] Can't access banking pages without login
- [ ] Session persists across page navigation
- [ ] Session clears on logout
- [ ] Browser back button doesn't show cached dashboard
- [ ] Can't manually navigate to protected routes

### Input Validation
- [ ] Empty username field rejected
- [ ] Empty password field rejected
- [ ] Short username (<3 chars) rejected
- [ ] Short password (<6 chars) rejected
- [ ] Invalid email format rejected
- [ ] Special characters handled in usernames
- [ ] SQL injection attempts blocked (JSON storage)
- [ ] Negative amounts rejected
- [ ] Zero amounts rejected

---

## Data Persistence Tests

### File Creation Tests
- [ ] `users.json` created after first signup
- [ ] `accounts.json` created after first login
- [ ] `transactions.json` created after first login
- [ ] Files remain after app restart
- [ ] Data survives application reload

### Data Integrity Tests
- [ ] User data saved correctly in users.json
- [ ] Account balances persist correctly
- [ ] Transaction history persists
- [ ] Multiple users' data isolated
- [ ] No data loss on app restart
- [ ] Correct user sees only their data

---

## User Interface Tests

### Navigation Tests
- [ ] Navigation bar visible on all pages
- [ ] Login/Signup links visible before login
- [ ] Dashboard/Accounts/Profile links visible after login
- [ ] Logout link visible when logged in
- [ ] Logo clickable and redirects to home
- [ ] All links work correctly

### Responsive Design Tests
- [ ] Page displays correctly on desktop (1920x1080)
- [ ] Page displays correctly on tablet (768x1024)
- [ ] Page displays correctly on mobile (375x667)
- [ ] Text readable on all screen sizes
- [ ] Buttons clickable on touch devices
- [ ] Forms work on mobile

### Flash Messages Tests
- [ ] Success messages display in green
- [ ] Error messages display in red
- [ ] Messages show appropriate icons
- [ ] Messages fade or disappear after interaction
- [ ] Multiple messages display correctly
- [ ] Messages have clear, helpful text

### Styling Tests
- [ ] Gradient background displays
- [ ] Cards have shadow effects
- [ ] Buttons have hover effects
- [ ] Links change color on hover
- [ ] Form inputs highlight on focus
- [ ] Colors are consistent throughout
- [ ] Spacing is consistent

---

## Edge Case Tests

### Boundary Tests
- [ ] Very long username (100+ chars)
- [ ] Very long password (100+ chars)
- [ ] Very large transfer amount (₹999,999,999)
- [ ] Transfer of ₹0.01 (minimum)
- [ ] Account names with special characters

### Concurrent User Tests
- [ ] Multiple users can signup
- [ ] Multiple users can login simultaneously
- [ ] Users' data remains isolated
- [ ] One user's logout doesn't affect others
- [ ] Simultaneous transfers work correctly

### Recovery Tests
- [ ] Can retry login after failed attempt
- [ ] Can retry transfer after error
- [ ] Can go back from form and retry
- [ ] Error messages don't break page
- [ ] Can use browser back button safely

---

## Performance Tests

- [ ] Page loads in < 2 seconds
- [ ] Transfer completes in < 1 second
- [ ] Login completes in < 1 second
- [ ] Dashboard renders smoothly
- [ ] No console errors in browser developer tools
- [ ] No memory leaks after multiple operations

---

## Browser Compatibility

- [ ] Works in Chrome
- [ ] Works in Firefox
- [ ] Works in Safari
- [ ] Works in Edge
- [ ] CSS gradients display correctly
- [ ] Animations work smoothly
- [ ] Flash messages visible

---

## Final Acceptance Tests

### Happy Path Scenario
1. [ ] Sign up new user
2. [ ] See success message
3. [ ] Login with new credentials
4. [ ] See welcome dashboard
5. [ ] Transfer money between accounts
6. [ ] Deposit money
7. [ ] Withdraw money
8. [ ] View transaction history
9. [ ] Check updated balances
10. [ ] Logout successfully

### Common User Flows
- [ ] Complete signup → login → transfer flow works
- [ ] Complete signup → login → deposit flow works
- [ ] Complete signup → login → withdraw flow works
- [ ] Complete signup → login → profile → logout works

---

## Known Limitations (Expected)

- [ ] Passwords stored in plain text (use hashing for production)
- [ ] No database (uses JSON files)
- [ ] No encryption (use HTTPS for production)
- [ ] No audit logging
- [ ] No transaction reversal
- [ ] Single server instance (no multi-server support)
- [ ] No mobile app

---

## Test Results Summary

| Category | Passed | Failed | Notes |
|----------|--------|--------|-------|
| Authentication | | | |
| Banking Features | | | |
| Security | | | |
| UI/UX | | | |
| Performance | | | |
| Compatibility | | | |

**Total Tests**: _____ / _____
**Pass Rate**: _____%
**Date Tested**: _______________
**Tester Name**: _______________

---

## Notes & Observations

```
[Space for additional notes]
```

---

**Testing Completed**: ☐ Yes ☐ No
**Ready for Production**: ☐ Yes ☐ No
**Issues Found**: ☐ None ☐ Minor ☐ Major

