package hellointerview.graph;
import java.util.*;

class Graph{
    Map<Integer, List<Integer>> adjList;

    Graph(){
        adjList = new HashMap<>();
    }

    public void addEdge(int u, int v){
        // add empty arraylist if map does not contain node u
        adjList.putIfAbsent(u, new ArrayList<>());
        adjList.putIfAbsent(v, new ArrayList<>());

        // for an Undirected graph - if there is an edge between u,v then v,u also there will be an edge
        adjList.get(u).add(v);
        adjList.get(v).add(u);
    }

    public List<Integer> getConnectedNodes(int u){
        return adjList.getOrDefault(u, new ArrayList<>());
    }
}

public class DetectCycleUndirectedGraphBFS {
    /**
     * In traversal any of the adjacent node is already visited and it is not the parent node of current node 
     * then there exists another path to that adjacent node, hence there is a cycle
     */

    public static boolean detectCycle(Graph g, int start, Set<Integer> visited){
        // Queue is with integer array, 0-node value, 1- parent value
        Queue<Integer[]> queue = new LinkedList<>();
        queue.add(new Integer[]{start, -1});
        visited.add(start);

        while(!queue.isEmpty()){
            Integer[] current = queue.poll();
            List<Integer> adjacency = g.adjList.get(current[0]);
            for(int node: adjacency){
                if(!visited.contains(node)){
                    visited.add(node);
                    // current node is the parent for adjacent node
                    queue.add(new Integer[]{node, current[0]});
                }else if(node != current[1]){ // Adjacency node is not parent node, so there is another path to that node
                    return true;
                }
            }
        }

        return false;
    } 

    public static void main(String[] arg){
        Graph g = new Graph();
        g.addEdge(0, 1);
        g.addEdge(1, 2);
        g.addEdge(1, 3);
        g.addEdge(2, 3);
        g.addEdge(3, 4);
        boolean isCycle = false;
        Set<Integer> visited = new HashSet<>();
        for(int node: g.adjList.keySet()){
            if(!visited.contains(node)){
                isCycle = detectCycle(g, node, visited);
            }
        }
        System.out.println(isCycle);
    }
}
