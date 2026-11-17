#include "bank_account.hpp"

#include <cmath>
#include <stdexcept>

BankAccount::BankAccount(double opening_balance)
    : balance_(opening_balance)
{
    if (!std::isfinite(opening_balance) || opening_balance < 0.0) {
        throw std::invalid_argument("opening balance must be finite and non-negative");
    }
}

void BankAccount::deposit(double amount)
{
    if (!std::isfinite(amount) || amount < 0.0) {
        throw std::invalid_argument("deposit amount must be finite and non-negative");
    }

    const double updated_balance = balance_ + amount;
    if (!std::isfinite(updated_balance)) {
        throw std::overflow_error("deposit would overflow the account balance");
    }
    balance_ = updated_balance;
}

void BankAccount::withdraw(double amount)
{
    if (!std::isfinite(amount) || amount < 0.0 || amount > balance_) {
        throw std::invalid_argument("withdrawal amount is invalid or exceeds the balance");
    }
    balance_ -= amount;
}

double BankAccount::balance() const noexcept
{
    return balance_;
}
