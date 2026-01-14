// PROBLEM DEFINITION
// ------------------
// Reverse each word in the input string.
// The order of the words will be unchanged.
// A word is made up of letters and/or numbers.
// Other characters (spaces, punctuation) will not be reversed.
// NOTES
// ------
// Write production quality code
// We prefer clarity over performance (though if you can achieve both - great!)
// You can use the language that best highlights your programming ability
// the template below is in C++
// A working solution is preferred (assert in main() should succeed)
// Bonus points for good tests
#include <string>
#include <cassert>
std::string reverse_words(const std::string& str)
{
    std::string answer;
    answer.reserve(str.size());

    std::string word;
    for (char c : str) {
        if (std::isalnum(static_cast<unsigned char>(c))) {
            word.push_back(c);
        } else {
            for (auto it = word.rbegin(); it != word.rend(); ++it) {
                answer.push_back(*it);
            }
            word.clear();
            answer.push_back(c);
        }
    }

    for (auto it = word.rbegin(); it != word.rend(); ++it) {
        answer.push_back(*it);
    }
    return answer;
}
int main()
{
std::string test_str = "String; 2be reversed...";
assert(reverse_words(test_str) == "gnirtS; eb2 desrever...");
return 0;
}