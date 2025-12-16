import java.util.Scanner;
import java.util.*;

/*
This class implements an algorithm that finds the minimum scalar product of two vectors 
 
Example 
vectorA = [1, 3, -5]
vectorB = [-2, 4, 1]

The idea is to take one vector in ascending and the other in descending order 
Then run through them multiplying a1 * b1, a2 * b2 ... 

Example 

vectorA = [-5, 1, 3]
vectorB = [4, 1, -2]
= -20 + 1 - 6 = -25

*/
class MinScalarProduct{

    public static void main(String[] args){

        Scanner scanner = new Scanner(System.in); 

        //read number of testcases t 
        int t = scanner.nextInt(); 

        //foreach testcase starting at 1, 2, 3, ... , n 
        for(int i = 1; i < t+1 ; i++){
            
            //read length of vectors 
            int v = scanner.nextInt(); 

            //initalize vectors
            long[] vectorA = new long[v];
            long[] vectorB = new long[v]; 


            //insert into vector A 
            for(int j = 0; j < v; j++){
                
                long val = scanner.nextInt();
                vectorA[j] = val;  
            }

            //insert into vector B 
            for(int j = 0; j < v; j++){
                
                long val = scanner.nextInt();
                vectorB[j] = val;  
            }

            //sort ascending order 
            Arrays.sort(vectorA); 
            //System.out.println("ascending order: " + Arrays.toString(vectorA));

            //sort descending order
            sortDesc(vectorB);
            //System.out.println("descending order: " + Arrays.toString(vectorB)); 
            
            long sum = 0; 

            for(int k = 0; k < v; k++){
                sum = sum + (vectorA[k] * vectorB[k]);
                //System.out.println("sum " + sum); 
            }

            System.out.println("Case #" +i+ ": " + sum); 
        }
    }


    //sorts an array in descending order
    public static void sortDesc(long[] arr)
    {
        long temp = 0;    //Temporary variable to store the element
        
         for (int i = 0; i < arr.length; i++)   //Holds each Array element
         {     
            for (int j = i+1; j < arr.length; j++)    //compares with remaining Array elements
            {     
               if(arr[i] < arr[j]) //Compare and swap
               {    
                   temp = arr[i];    
                   arr[i] = arr[j];    
                   arr[j] = temp;    
               }     
            }     
        } 
    }
}