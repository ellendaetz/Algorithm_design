import java.util.*; 
import java.util.Scanner;
import java.util.ArrayList;

class Object{

    int value; 
    int weight; 

    public Object(int value, int weight){

        this.value = value; 
        this.weight = weight; 
    }
}


class Knapsack{

    public static void main (String[] args){
        
        Scanner scanner = new Scanner(System.in);

        //read the capacity of the knapsack     
        int knapsack_capcity = scanner.nextInt();  

        //read the number of objects 
        int n = scanner.nextInt();  

        ArrayList<Object> objects = new ArrayList<>(n);

        //read each object's value and weight  
        for(int i = 0; i < n; i++){

            int value = scanner.nextInt();  
            int weight = scanner.nextInt(); 
            objects.add(new Object(value, weight)); 

        }

        for(int i = 0; i < n; i++){

            System.out.println(objects.get(i).value + " " + objects.get(i).weight);

        }
        
        // Initialize a table where individual rows represent items
        // and columns represent the weight of the knapsack        
        int[][] table = new int[n + 1][knapsack_capcity + 1]; 

        // Loop to initially filled the
        for (int i = 0; i < N ; i++){

            for (int j = 0; j < W; j++){
                table[i][j] = 0;
            } 
        }

        //complete the table with the right values 
        for (int item = 0; item <= n; item++) {
            for (int capacity = 1; capacity <= w; capacity++) {
                int maxValWithoutCurr = mat[item - 1][capacity]; // This is guaranteed to exist
                int maxValWithCurr = 0; // We initialize this value to 0
                
                int weightOfCurr = wt[item - 1]; // We use item -1 to account for the extra row at the top
                if (capacity >= weightOfCurr) { // We check if the knapsack can fit the current item
                    maxValWithCurr = val[item - 1]; // If so, maxValWithCurr is at least the value of the current item
                    
                    int remainingCapacity = capacity - weightOfCurr; // remainingCapacity must be at least 0
                    maxValWithCurr += mat[item - 1][remainingCapacity]; // Add the maximum value obtainable with the remaining capacity
                }
                
                mat[item][capacity] = Math.max(maxValWithoutCurr, maxValWithCurr); // Pick the larger of the two
            }
        }
    }
}

