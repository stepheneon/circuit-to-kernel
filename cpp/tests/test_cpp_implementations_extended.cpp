#ifdef NDEBUG
#undef NDEBUG
#endif

#include "bank_account.hpp"
#include "smart_pointer_tree.hpp"
#include "strict_int_parser.hpp"
#include "template_clamp.hpp"
#include "word_frequency.hpp"

#include <cassert>
#include <cmath>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

template <typename Error, typename Function>
void expect_throw(Function&& function)
{
    bool caught = false;
    try {
        function();
    } catch (const Error&) {
        caught = true;
    }
    assert(caught);
}

static void test_bank_account()
{
    BankAccount account(0.0);
    assert(account.balance() == 0.0);
    account.deposit(125.5);
    account.withdraw(25.5);
    assert(std::abs(account.balance() - 100.0) < 1e-9);

    expect_throw<std::invalid_argument>([] { BankAccount invalid(-1.0); });
    expect_throw<std::invalid_argument>([&] { account.deposit(-0.1); });
    expect_throw<std::invalid_argument>([&] { account.withdraw(-0.1); });
    expect_throw<std::invalid_argument>([&] { account.withdraw(100.01); });
    expect_throw<std::invalid_argument>([] {
        BankAccount invalid(std::numeric_limits<double>::quiet_NaN());
    });
    expect_throw<std::invalid_argument>([&] {
        account.deposit(std::numeric_limits<double>::infinity());
    });
    expect_throw<std::invalid_argument>([&] {
        account.withdraw(std::numeric_limits<double>::quiet_NaN());
    });
    assert(account.balance() == 100.0);

    BankAccount large(std::numeric_limits<double>::max());
    expect_throw<std::overflow_error>([&] {
        large.deposit(std::numeric_limits<double>::max());
    });
    assert(large.balance() == std::numeric_limits<double>::max());
}

static void test_word_frequency()
{
    assert(frequencies({}).empty());
    const auto counts = frequencies({"a", "b", "a", "", ""});
    assert(counts.at("a") == 2);
    assert(counts.at("b") == 1);
    assert(counts.at("") == 2);
}

static void test_smart_pointer_tree()
{
    assert(sum(nullptr) == 0);
    auto root = std::make_unique<Node>(-1);
    root->left = std::make_unique<Node>(7);
    root->left->left = std::make_unique<Node>(-3);
    assert(sum(root.get()) == 3);
}

static void test_clamp()
{
    assert(clamp_value(-1, 0, 10) == 0);
    assert(clamp_value(5, 0, 10) == 5);
    assert(clamp_value(11, 0, 10) == 10);
    assert(clamp_value(2.5, 0.0, 2.0) == 2.0);
    expect_throw<std::invalid_argument>([] { (void)clamp_value(5, 10, 0); });
}

static void test_integer_parser()
{
    assert(parse_int_strict("-42") == -42);
    assert(parse_int_strict("+7") == 7);
    assert(parse_int_strict("-0") == 0);
    expect_throw<std::invalid_argument>([] { (void)parse_int_strict(""); });
    expect_throw<std::invalid_argument>([] { (void)parse_int_strict("+"); });
    expect_throw<std::invalid_argument>([] { (void)parse_int_strict("--3"); });
    expect_throw<std::invalid_argument>([] { (void)parse_int_strict("5 "); });
    expect_throw<std::invalid_argument>([] { (void)parse_int_strict("2x"); });
    expect_throw<std::invalid_argument>([] { (void)parse_int_strict(" 2"); });
    expect_throw<std::out_of_range>([] {
        (void)parse_int_strict("999999999999999999999");
    });
}

int main()
{
    test_bank_account();
    test_word_frequency();
    test_smart_pointer_tree();
    test_clamp();
    test_integer_parser();
    return 0;
}
