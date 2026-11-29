package hellointerview.graph.topologicalsort;

import java.util.*;

public class DirectedGraph{
    Map<Integer, List<Integer>> adjList;

    public DirectedGraph(){
        adjList = new HashMap<>();
    }

    public void addEdge(int u, int v){
        // add empty arraylist if map does not contain node u or v
        adjList.putIfAbsent(u, new ArrayList<>());
        // we need to add empty list for both nodes u and v, otherwise if we add only u then v might not be added into the map itself
        adjList.putIfAbsent(v, new ArrayList<>());

        adjList.get(u).add(v);
    }

    public List<Integer> getConnectedNodes(int u){
        return adjList.getOrDefault(u, new ArrayList<>());
    }
}
