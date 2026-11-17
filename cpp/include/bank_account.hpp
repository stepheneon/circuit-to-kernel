#ifndef CIRCUIT_TO_KERNEL_BANK_ACCOUNT_HPP
#define CIRCUIT_TO_KERNEL_BANK_ACCOUNT_HPP

// Demonstrates validated scalar balance updates using double precision.
// Inputs must be finite and nonnegative; invalid amounts throw invalid_argument
// and deposit overflow throws overflow_error. Operations are O(1); callers
// coordinate concurrent access to shared instances.
class BankAccount {
public:
    explicit BankAccount(double opening_balance);

    void deposit(double amount);
    void withdraw(double amount);
    double balance() const noexcept;

private:
    double balance_{0.0};
};

#endif
