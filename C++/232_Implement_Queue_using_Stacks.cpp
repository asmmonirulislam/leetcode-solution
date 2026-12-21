// URL: https://leetcode.com/problems/implement-queue-using-stacks/

class MyQueue {
public:

    stack<int>input, output;
    
    void transfer() {
        if(output.empty()) {
            while(!input.empty()) {
                output.push(input.top());
                input.pop();
            }
        }
    }
    
    void push(int x) {
        input.push(x);
    }
    
    int pop() {
        transfer();
        int front = output.top();
        output.pop();
        return front;
    }
    
    int peek() {
        transfer();
        return output.top();
    }
    
    bool empty() {
        return input.empty() and output.empty();
    }
};

/**
 * Your MyQueue object will be instantiated and called as such:
 * MyQueue* obj = new MyQueue();
 * obj->push(x);
 * int param_2 = obj->pop();
 * int param_3 = obj->peek();
 * bool param_4 = obj->empty();
 */