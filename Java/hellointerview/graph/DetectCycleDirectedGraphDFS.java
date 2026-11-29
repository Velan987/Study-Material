package hellointerview.graph;

import java.util.*;

class DirectedGraph{
    Map<Integer, List<Integer>> adjList;

    DirectedGraph(){
        adjList = new HashMap<>();
    }

    public void addEdge(int u, int v){
        // add empty arraylist if map does not contain node u
        adjList.putIfAbsent(u, new ArrayList<>());

        adjList.get(u).add(v);
    }

    public List<Integer> getConnectedNodes(int u){
        return adjList.getOrDefault(u, new ArrayList<>());
    }
}

public class DetectCycleDirectedGraphDFS {
    /**
     * In directed graph if two paths are there for a node then that is not a cycle
     * ex: 2->3->5 and 2->4->5 here from 5 we cannot go to 3 or 4 so it wont form a cycle
     * in directed graph if we are visiting the same node on the same path then only it is a cycle
     * 
     * To solve this we will have 2 variables (visited, path)
     * whenever visiting a node we will add in both variables if it is not visited already
     * if we backtrack ie 2->3->5 we traversed visited=[2,3,5] and path=[2,3,5]
     * from 5 there is no outgoing edge, so we will move one step up and check other edges ie other edges of 3
     * In this time we have visited 2,3,5 but we are in 3 so we will remove 5 from path
     * suppose 2->7->8->9->7
     * in this when we are in 9, visited=[2,7,8,9] and path=[2,7,8,9]
     * from 9 there is an edge to 7, 7 is already visited and it is visited in the current path only (path variable also has 7)
     * so it is a cycle
     * 
     * https://www.youtube.com/watch?v=Exvy4GvTets
     */

    public static boolean isCyclicDFS(DirectedGraph g, int start, Set<Integer> visited, Set<Integer> path){
        
        visited.add(start);
        path.add(start);
        List<Integer> conntectedNodes = g.getConnectedNodes(start);

        for(int node: conntectedNodes){
            // Adjacency node is not already visited, then do DFS
            if(!visited.contains(node)){
                if(isCyclicDFS(g, node, visited, path)){ // DFS returns true means cycle is detected
                    return true;
                }
            }else if(path.contains(node)){ // Node is visited in same path, then it is a cycle
                return true;
            }
        }
        // Remove the current node while backtracking
        path.remove(start);

        return false;
    }

    public static boolean detectCycle(DirectedGraph graph){
        Set<Integer> visited = new HashSet<>();
        Set<Integer> path = new HashSet<>();

        for(int node: graph.adjList.keySet()){
            if(!visited.contains(node)){
                if(isCyclicDFS(graph, node, visited, path)){
                    return true;
                }
            }
        }
        return false;
    }

    public static void main(String[] args) {
        DirectedGraph graph = new DirectedGraph();
        graph.addEdge(1, 2);
        graph.addEdge(2, 3);
        graph.addEdge(3, 5);
        graph.addEdge(2, 4);
        graph.addEdge(4, 5);
        graph.addEdge(2, 7);
        graph.addEdge(7, 8);
        graph.addEdge(8, 9);
        graph.addEdge(9, 7);

        System.out.print(detectCycle(graph));
    }
}
