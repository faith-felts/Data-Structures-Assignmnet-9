class Person:
  def __init__(self, name):
    self.name = name
    self.friends = []  # List of connected friends
    
  def add_friend(self, other_friend):
    # Connect this friend to another friend
    if other_friend not in self.friends:
      self.friends.append(other_friend)
    else:
        print(f"{self.name} is already friends with {other_friend.name}.") 

# Create individual friends
alex = Person("Alex")
jordan = Person("Jordan")
print(alex.friends) # []
alex.add_friend(jordan)
print(alex.friends[0].name) 

class SocialNetwork:
  def __init__(self):
    self.people = {} 
    
  def add_person(self, name):
    if name in self.people:
      print(f"Person '{name}' already exists.")
    else:
      self.people[name] = Person(name)
    
  def add_friendship(self, person1_name, person2_name):
    if person1_name  not in self.people or person2_name not in self.people:
      print(f"Friendship not created. '{person1_name}' or '{person2_name}' do not exist!")
      return
    if person1_name == person2_name:
        print(f"Cannot add friendship between '{person1_name}' and themselves.")
        return
      
    person1 = self.people[person1_name]
    person2 = self.people[person2_name]
                
    # Create bidirectional connection

    person1.add_friend(person2)
    person2.add_friend(person1)

  def print_network(self): 
    for person_name, person_obj in self.people.items(): 
      # List of connected friends 
      connection_names = [c.name for c in person_obj.friends]
      
      # Join names with a comma
      connected_friends = ", ".join(connection_names) 
      print(f"{person_name} is friends with: {connected_friends}")


network = SocialNetwork()

# Add people
network.add_person("Alex")
network.add_person("Jordan") 
print(network.people) # {'Alex': <__main__.Person object at 0x1004c7380>,'Jordan': <__main__.Person object at 0x10503d810>}
network.add_person("Morgan")
network.add_person("Taylor")
network.add_person("Casey")
network.add_person("Riley")

# Create friendships
network.add_friendship("Alex", "Jordan")
network.add_friendship("Alex", "Morgan")
network.add_friendship("Jordan", "Taylor")
network.add_friendship("Jordan", "Johnny") # "Friendship not created. Johnny doesn't exist!"
network.add_friendship("Morgan", "Casey")
network.add_friendship("Taylor", "Riley")
network.add_friendship("Casey", "Riley")
network.add_friendship("Morgan", "Riley")
network.add_friendship("Alex", "Taylor")


# Edge case: Add friendship with non-existent person
network.add_friendship("Jordan", "Jamie")  # 'Jamie' not in network

# Edge case: Self-friendship
network.add_friendship("Alex", "Alex")



# Edge case: repeated friendship
network.add_friendship("Taylor", "Alex") # Taylor is already friends with Alex; Alex is already friends with Taylor



network.print_network()
   
   
'''
Why is a graph the right structure to represent a social network?
A graph is the right date structure to represent a social network because it models graph-like and non-linear relationships well. 
In the social network, each person is a node and each friendship is an edge connecting two nodes. This structure allows friendships to be bidirectional.
And since they are biodirectional, they easily supports complex interconnected relationships. With a graph, it is simple to represent mutual friendships, 
shared connections, or clusters of friends that would be difficult to capture efficiently in other data structures.

Why wouldn’t a list or tree work as well for this?
A list would not work as well because it only provides a linear display of collected items. While a list can store people, it cannot easily represent the multiple connections 
each person node might have. A tree also fails to model social relationships accurately because it enforces a parent-child hierarchy. friendships and 
interpersional relations in real life are not hierarchical. Conversly, graphs allows many complex, non-hierarchical connections, which better emulates real-world social networks.

What performance or structural trade-offs did you notice when adding friends or printing the network?
When adding friends, one trade-off is the need to update both nodes to maintain a bidirectional relationship. 
This adds some extra complexity but ensures that friendships are accurately represented from both sides. 
Printing the network also grows more computationally expensive as the number of people and connections increases
Even still, these trade-offs are often acceptable for the flexibility and expressiveness that a graph provides. 
'''

