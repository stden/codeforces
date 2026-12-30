// Идея: числа и их сумма доходят до 2^63 - 1. В int (до 2^31 - 1) они не помещаются,
// а 64-битный знаковый long вмещает ровно до 2^63 - 1, поэтому складываем в нём
// без переполнения. Время O(1), память O(1).
using System;

class Program {
    static void Main() {
        string[] nums = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        Console.WriteLine(long.Parse(nums[0]) + long.Parse(nums[1]));
    }
}
