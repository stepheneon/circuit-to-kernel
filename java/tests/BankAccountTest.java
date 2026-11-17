/** Exercise account mutations, balance preservation, and rejected withdrawals. */
public class BankAccountTest {
    public static void main(String[] args) {
        BankAccount account = new BankAccount(100);
        account.deposit(25);
        account.withdraw(40);
        if (Math.abs(account.balance() - 85) > 1e-9) {
            throw new AssertionError();
        }

        boolean rejected = false;
        try {
            account.withdraw(1000);
        } catch (IllegalArgumentException expected) {
            rejected = true;
        }
        if (!rejected) {
            throw new AssertionError();
        }
        System.out.println("BankAccountTest PASS");
    }
}
