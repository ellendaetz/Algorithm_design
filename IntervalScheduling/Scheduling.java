import java.util.Scanner;
import java.util.*;

//Interval class represents an interval with starting time and finishing time
class Interval{
    
    int start; 
    int finish; 

    public Interval(int start, int finish){
        this.start = start; 
        this.finish = finish; 
    }

    //used to print interval
    @Override
    public String toString(){
        return "Interval [start= " + start + ", finish= " + finish + "]"; 
    }
}

//The IntervalComparator is used to compare finish time which is needed when adding interval in pq
class IntervalComparator implements Comparator<Interval> {
    
    @Override
    public int compare(Interval i1, Interval i2){
        
        //give me the interval with the earliest finish
        //i2.finish - i1.finish means the latest finish
        return i1.finish - i2.finish; 

    }
}

public class Scheduling{

    public static void main(String[] args){

        //creates scanner to read input 
        Scanner scanner = new Scanner(System.in);  

        //read number of intervals 
        int n = Integer.parseInt(scanner.nextLine()); 

        //priority queue holding intervals ordered by finishing time 
        IntervalComparator comparator = new IntervalComparator(); 
        PriorityQueue<Interval> pq = new PriorityQueue<>(n, comparator);


        //read intervals and add to priority queue         
        for(int i = 0; i < n; i++){

            int start = scanner.nextInt(); 
            int finish = scanner.nextInt();     
            //System.out.println("start: " + start + " finish: " + finish); 

            pq.add(new Interval(start, finish));    
        }

        //keeps track of previous interval's finish time
        int prevFinish = 0; 

        //the total number of compatible intervals 
        int countCompatable = 0; 
      
        //interval scheduling algorithm 
        for(int i = 0; i < n ; i++){
                        
            //if compatible
            if(prevFinish <= pq.peek().start){
                
                countCompatable = countCompatable+1; 
                prevFinish = pq.peek().finish; 
                pq.remove();

            }else{

                pq.remove(); 

            }
        }

        //print number of compatible intervals 
        System.out.println(countCompatable); 
    }               
}