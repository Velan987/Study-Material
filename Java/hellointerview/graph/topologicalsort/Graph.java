package hellointerview.graph.topologicalsort;

import java.util.*;

public class Graph{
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

    public static void main(String[] arg){
        Graph g = new Graph();
        g.addEdge(1,2);
        g.addEdge(1, 3);
        g.addEdge(2, 4);
        g.addEdge(3, 4);
        g.getConnectedNodes(1);
        System.out.println(g.adjList);
    }
}