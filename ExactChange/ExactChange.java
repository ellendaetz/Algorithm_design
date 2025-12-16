import java.util.Scanner;
import java.util.*; 
import java.util.Arrays;

class ExactChange {

    public static void main (String[] args){

        Scanner scanner = new Scanner(System.in);  

        //read the numbers of tests  
        int t = scanner.nextInt();

        //read the price 
        int price = scanner.nextInt(); 

        //read the number of bills and coins
        int n = scanner.nextInt(); 

        int max_value = 10000;

        //array with the coins and bills
        int[] coins = new int[n];

        //read the value of each bill and coin 
        for(int i = 0; i < n; i++){

            int value = scanner.nextInt(); 
            coins[i] = value;
        }    

        int[] dp = new int[max_value + 1];
        Arrays.fill(dp, Integer.MAX_VALUE);
        dp[0] = 0;

        //go over each coin and set a  
        for(int coin : coins){
            for (int amount = coin; amount <= max_value; amount++) {
                if (dp[amount - coin] != Integer.MAX_VALUE) {
                    dp[amount] = Math.min(dp[amount], dp[amount - coin] + 1);
                }
            }
        }
            
        System.out.println("dp[500] : " + dp[500]);
        System.out.println("dp[1000] : " + dp[1000]);
        System.out.println("dp[1500] : " + dp[1500]);
        System.out.println("dp[2000] : " + dp[2000]);
        System.out.println("dp[3000] : " + dp[3000]);


        //initialize the minimum amount payed and minimum number of coins 
        int minAmountPaid = 0; 
        int minCoinsUsed = 0; 

        //find the minimum price and coins 
        for (int amount = price; amount <= max_value; amount++) {
            
            //System.out.println("amount: " + amount + " max: " + max_value);
            //System.out.println("dp[amount]: " + dp[amount]);

            if (dp[amount] != Integer.MAX_VALUE) {
                minAmountPaid = amount;
                minCoinsUsed = dp[amount];
                break;
            }
        }

        System.out.println(minAmountPaid + " " + minCoinsUsed);

    }
}