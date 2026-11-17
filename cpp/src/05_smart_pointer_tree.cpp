#include "smart_pointer_tree.hpp"

Node::Node(int node_value)
    : value(node_value)
{
}

long long sum(const Node* node)
{
    if (node == nullptr) {
        return 0;
    }
    return node->value + sum(node->left.get()) + sum(node->right.get());
}
