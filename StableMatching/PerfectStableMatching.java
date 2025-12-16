import java.io.BufferedReader;
import java.io.Console;
import java.io.InputStreamReader;
import java.util.LinkedList;
import java.util.StringTokenizer;
import java.util.Scanner;

class StablePerfectMatching {

    static public void main(String[] args) throws Exception {

        Scanner scanner = new Scanner(System.in);

        int n = scanner.nextInt(); // read the number of following lines
        int m = scanner.nextInt(); // read m ?? 
      
        for (int i = 0; i < n; i++) {

            // Read the entire line
            String line = scanner.nextLine();

            // Split the line into words (tokens) using space as a delimiter
            String[] words = line.split(" ");

            // The first token is the name of the vertex
            String vertexName = words[0];

            // The remaining tokens are the preferences
            String[] preferences = new String[words.length];

            for (int j = 0; j < words.length; j++) {
                    
                preferences[j] = words[j];
        
            }
            

            // Output the vertex and its preferences (for debugging or further processing)
            System.out.println("Vertex: " + vertexName);
            System.out.print("Preferences: ");

            for (String preference : preferences) {
                
                System.out.print(preference + " ");
            
            }

            System.out.println();
        
        
            String[] names = new String[n * 2];

            int[][] manPref = new int[n][n]; // proposers
            int[] next = new int[n];

            int[][] womanPref = new int[n][n]; // rejectors
        }   

    }

}
