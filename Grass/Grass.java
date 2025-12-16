import java.util.Scanner;
import java.util.*; 

class Sprinkler{
    
    int position;
    int radius;  
    int left = position - radius; 
    int right = position + radius;

    public Sprinkler(int position, int radius){
        
        this.position = position; 
        this.radius = radius;   
        this.left = position - radius; 
        this.right = position + radius; 
    }  

    @Override
    public String toString(){
        return "Sprinkler (position, radius): " + position + " , " + radius + " (left, right): " + left + " , " + right;
    }
}

class SprinklerComparator implements Comparator<Sprinkler> {
    
    @Override
    public int compare(Sprinkler s1, Sprinkler s2){
        
        //give me the interval with the earliest finish
        //i2.finish - i1.finish means the latest finish
        return s1.left - s2.left; 
    }
}

public class Grass{

    public static void main(String[] args){

        Scanner scanner = new Scanner(System.in);  

        //read numbers of sprinklers 
        int n = scanner.nextInt();

        //read length of grass strip  
        int l = scanner.nextInt(); 

        //read width of grass strip 
        int w = scanner.nextInt(); 

        System.out.println("n: " + n + " l: " + l + " w: " + w);

        SprinklerComparator comparator = new SprinklerComparator(); 
        PriorityQueue<Sprinkler> pq = new PriorityQueue<>(n, comparator); 

        //read sprinklers and add them to PQ by earliest starting time 
        for(int i = 0; i < n ; i++){

            int position = scanner.nextInt(); 
            int radius = scanner.nextInt(); 

            pq.add(new Sprinkler(position, radius)); 
            System.out.println(pq.poll());

            
        } 

        

    }

}