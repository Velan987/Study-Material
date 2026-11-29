package hellointerview.graph.topologicalsort;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class KhansBFS {

    public static void khanTopologocalSort(DirectedGraph graph){
        int numOfNodes = graph.adjList.size();
        // Since the given graph is starts with 0, we can use array here or else we need to use map
        // while creating graph and in addEdge, we need to add empty list for both nodes u and v, otherwise if we add only u then v might not be added into the map itself
        int[] indegree = new int[numOfNodes];

        // calculate dependency map
        for(int i=0; i<numOfNodes; i++){
            // for node 0, if there is an dependency then for that dependent node's indegree has to be increased
            for(int node: graph.adjList.getOrDefault(i, new ArrayList<>())){
                System.out.println(node);
                indegree[node]++;
            }
        }

        // Put all zero indegree nodes to queue
        Queue<Integer> queue = new LinkedList<>();
        for(int i=0; i<numOfNodes; i++){
            if(indegree[i] == 0){
                queue.add(i);
            }
        }
        List<Integer> topologicalOrder = new ArrayList<>();

        while(!queue.isEmpty()){
            int node = queue.poll();
            // queue will have only zero indegree elements
            topologicalOrder.add(node);

            // Since one node is removed, all of its outgoing edges should be removed
            for(int adjacent: graph.adjList.getOrDefault(node, new ArrayList<>())){
                // Edge will be like this node -> adjacent
                // so since node is removed, adjacents indegree has to be reduced
                indegree[adjacent]--;

                if(indegree[adjacent] == 0){
                    queue.offer(adjacent);
                }
            }
        }

        System.out.println(topologicalOrder);
    }

    public static void main(String[] args) {
        DirectedGraph graph = new DirectedGraph();
        graph.addEdge(0, 1);
        graph.addEdge(0, 2);
        graph.addEdge(1, 3);
        graph.addEdge(1, 4);
        graph.addEdge(2, 3);
        graph.addEdge(3, 5);
        graph.addEdge(4, 5);

        khanTopologocalSort(graph);
    }
}
