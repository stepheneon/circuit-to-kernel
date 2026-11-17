#ifndef CIRCUIT_TO_KERNEL_SMART_POINTER_TREE_HPP
#define CIRCUIT_TO_KERNEL_SMART_POINTER_TREE_HPP

#include <memory>

// Node owns children via unique_ptr, releasing subtrees on destruction.
// sum() traverses every node in O(n) time and O(h) recursion stack, where h
// is tree height. The caller must avoid overflowing the long long result.
struct Node {
    explicit Node(int node_value);

    int value;
    std::unique_ptr<Node> left;
    std::unique_ptr<Node> right;
};

long long sum(const Node* node);

#endif
