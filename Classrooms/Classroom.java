import java.util.Scanner;
import java.util.*; 

class Activity {
    
    int start; 
    int end; 
    
    public Activity(int start, int end){
        
        this.start = start; 
        this.end = end;  
    }  
}

class RoomComparator implements Comparator<Activity> {
    
    @Override
    public int compare(Activity a1, Activity a2){
        
        // sort ascending by finishing time 
        return a1.end - a2.end; 
    }
}

class Classroom {

    public static void main(String[] args){
        
        Scanner scanner = new Scanner(System.in);  

        //read numbers of activities  
        int n = scanner.nextInt();

        // read numbers of classrooms
        int k = scanner.nextInt(); 

        RoomComparator comparator = new RoomComparator(); 
        PriorityQueue<Activity> pq = new PriorityQueue<>(n, comparator); 

        // read earliest activity 
        for(int i = 0; i < n ; i++){

            int start = scanner.nextInt(); 
            int end = scanner.nextInt(); 

            pq.add(new Activity(start, end)); 
        } 

        //keeps track of previous interval's finish time
        int prevFinish = 0; 

        //keeps track of compatable activities
        int countCompatable = 0; 

        //for each classroom find compatable activities
        for(int i = 0; i < k; i++){

            //go through all activities
            for(int j = 0; j < pq.size(); j++){
                
                //if compatable 
                if(prevFinish <= pq.peek().start){ 

                    countCompatable = countCompatable+1; 
                    prevFinish = pq.peek().end; 
                    pq.remove();
                
                }else{

                    // reset finish time for the next classroom
                    prevFinish = 0; 
                }               
            }
        }

        System.out.println(countCompatable);

    }      
}