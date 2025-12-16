import java.util.*; 
import java.util.Scanner;
import java.util.ArrayList;

/* Why is fib 50 giving me a wrong answer? */

class Fibonacci{
    
    // Function to calculate Fibonacci number dynamically
        static long fibonacci(int n) {
            
            // Base cases: fib(0) fib(1)
            if (n <= 0) return 0;
            if (n == 1) return 1;

            // Array to store Fibonacci numbers
            long[] fib = new long[n + 1];

            // Initial values
            fib[0] = 0;
            fib[1] = 1;

            // Calculate Fibonacci numbers and store them
            // starts at fib 2 
            for (int i = 2; i <= n; i++) {
                fib[i] = fib[i - 1] + fib[i - 2];
            }

            // Return the nth Fibonacci number
            return fib[n];
        }

        // Dynamic fibonacci 
        public static void main (String[] args){

            Scanner scanner = new Scanner(System.in);
            
            //read the capacity of the knapsack     
            int fib_num = scanner.nextInt();  

            long result = fibonacci(fib_num); 

            System.out.println(result);

        }
}


