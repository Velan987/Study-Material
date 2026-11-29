package hellointerview.graph.topologicalsort;

import java.util.LinkedList;
import java.util.Queue;

public class BipartiteGraph {

    public static boolean isBipartite(Graph g){
        Queue<Integer> queue = new LinkedList<>();
        int numOfVertex = g.adjList.size();
        int[] colour = new int[numOfVertex];

        // push first node to queue and mark the colour - 
        queue.offer(0);
        colour[0] = 1; // for example 1-red, 2-green, 0-not coloured

        while(!queue.isEmpty()){
            int node = queue.poll();
            // colour all adjacent nodes
            for(int adjacent: g.adjList.get(node)){
                // if adjacent node is not coloured then that is not visited
                if(colour[adjacent] == 0){
                    // if current node colour is 1(red) then adjacent should be 2(green)
                    colour[adjacent] = colour[node] ==1 ? 2 :1; 
                    // After colouring the adjacent node add it to queue
                    queue.offer(adjacent);
                }else{ // Adjacent node already coloured then we need to check current ndoe and adjacent node's colours are different
                    // If both colours are same then that is not a bipartite
                    if(colour[node] == colour[adjacent]){
                            return false;
                        }
                }
            }
        }

        return true;
    }
    public static void main(String[] args) {
        
        Graph bipartiteGraph = new Graph();
        bipartiteGraph.addEdge(0, 1);
        bipartiteGraph.addEdge(1, 2);
        bipartiteGraph.addEdge(2, 3);
        bipartiteGraph.addEdge(3, 4);
        bipartiteGraph.addEdge(4, 5);
        bipartiteGraph.addEdge(5, 6);
        bipartiteGraph.addEdge(6, 7);
        bipartiteGraph.addEdge(7, 2);

        Graph nonBipartiteGraph = new Graph();
        nonBipartiteGraph.addEdge(0, 1);
        nonBipartiteGraph.addEdge(0, 2);
        nonBipartiteGraph.addEdge(1, 2);

        System.out.println(isBipartite(bipartiteGraph));
        System.out.println(isBipartite(nonBipartiteGraph));
    }
}
