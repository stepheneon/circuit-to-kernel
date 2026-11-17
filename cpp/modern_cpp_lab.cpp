#include <iostream>
#include <memory>
#include <string>
#include <unordered_map>
#include <vector>

class Resource {
public:
    explicit Resource(std::string name) : name_(std::move(name)) {
        std::cout << "acquire " << name_ << "\n";
    }
    ~Resource() { std::cout << "release " << name_ << "\n"; }
    const std::string& name() const { return name_; }
private:
    std::string name_;
};

template <typename T>
T square(T x) { return x * x; }

int main() {
    std::vector<int> values{1, 2, 3, 4};
    std::unordered_map<std::string, int> counts{{"systems", 2}, {"algorithms", 1}};
    auto resource = std::make_unique<Resource>("demo");

    std::cout << "squares:";
    for (int v : values) std::cout << ' ' << square(v);
    std::cout << "\n";
    std::cout << "systems count=" << counts.at("systems") << "\n";
    std::cout << "resource=" << resource->name() << "\n";
}
