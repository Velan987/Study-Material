package hellointerview.graph.topologicalsort;

import java.util.*;

public class DFSTopological {

    /**
     * From directed graph we will have edges like it should start from 1->2, in topological sort we will get linear ordering of the vertices in a DAG, in that for every directed edge u->v, node u comes before node v in the result. 
In real world, it is used to identify dependant task. In the image, T2 and T3 can only be started after T1 finishes like this.
Why it can be done only in Directed graph, because in undirected graph we can start from any node, From T2 also we can go to T1, so this dependency thing we can not find. 
Even in directed graph it should be Acyclic, because if it has a cycle then no process can start and it will be a deadlock kind of scenario. 
In program with DFS approach we will use visited set as usual and one stack. While backtracking we will add node in to stack. Basically if there is no child node for a node (that is the end node) and all child nodes are already in the stack then that scenario we will add that node in to the stack. In this way last node will be inserted first into the sack and so on. So the starting node will be the top of the stack. Independent tasks or nodes will be in top of the stack, while printing the stack we will get the actual topological sort.
https://www.youtube.com/watch?v=ldsh1gHm4qo
    Same DFS steps, additionaly one stack push operation while backtracking
     */
    public static void dfs(DirectedGraph g, int start, Set<Integer> visited, Stack<Integer> stack){
        visited.add(start);

        List<Integer> adjacenies = g.adjList.getOrDefault(start, new ArrayList<>());
        for(int adjacent: adjacenies){
            if(!visited.contains(adjacent)){
                dfs(g, adjacent, visited, stack);
            }
        }
        stack.push(start);
    }

    public static List<Integer> topologicalsort(DirectedGraph graph){
        Set<Integer> visited = new HashSet<>();
        Stack<Integer> stack = new Stack<>();

        for(int node: graph.adjList.keySet()){
            if(!visited.contains(node)){
                dfs(graph, node, visited, stack);
            }
        }

        List<Integer> result = new ArrayList<>();
        while(!stack.isEmpty()){
            result.add(stack.pop());
        }
        return result;
    }
    public static void main(String[] args) {
        DirectedGraph graph = new DirectedGraph();
        graph.addEdge(0, 1);
        graph.addEdge(0, 2);
        graph.addEdge(1, 3);
        graph.addEdge(2, 3);
        graph.addEdge(3, 4);

        System.out.println(topologicalsort(graph));
    }
}
