/**
 * Mutable balance model with validated nonnegative finite amounts.
 *
 * Operations are O(1) and use double-precision scalar arithmetic. Callers
 * coordinate concurrent access when sharing an instance between threads.
 */
public class BankAccount {
    private double balance;

    /**
     * Initialize the account with a finite, nonnegative scalar balance.
     *
     * @throws IllegalArgumentException if the opening balance is invalid
     */
    public BankAccount(double openingBalance) {
        validateAmount(openingBalance);
        this.balance = openingBalance;
    }

    public double balance() {
        return balance;
    }

    /**
     * Increase the balance by a positive, finite amount.
     *
     * @throws IllegalArgumentException if the amount is invalid or the sum overflows
     */
    public void deposit(double amount) {
        if (amount <= 0.0) {
            throw new IllegalArgumentException("deposit must be positive");
        }
        validateAmount(amount);
        double updated = balance + amount;
        if (!Double.isFinite(updated)) {
            throw new IllegalArgumentException("balance overflow");
        }
        balance = updated;
    }

    /**
     * Deduct a positive, finite amount without allowing a negative balance.
     *
     * @throws IllegalArgumentException if the amount is invalid or exceeds the balance
     */
    public void withdraw(double amount) {
        if (amount <= 0.0 || !Double.isFinite(amount) || amount > balance) {
            throw new IllegalArgumentException("invalid withdrawal");
        }
        balance -= amount;
    }

    private static void validateAmount(double amount) {
        if (!Double.isFinite(amount) || amount < 0.0) {
            throw new IllegalArgumentException("amount must be finite and nonnegative");
        }
    }
}
