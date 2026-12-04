/*********************************************************
Program: This is the server service that is used to connect to the client
Purpose: The purpose of this program is to setup a service that will sit and wait for an incomming client connection, send a message to the client once the connection is made, then close the connection.
This service will illustrate also to the student the concept of using sockets.
*/
#include<stdio.h>
#include<stdlib.h>
#include<netinet/in.h>
#include<sys/socket.h>
#include<sys/types.h>
#include<unistd.h>


int main(int argc, char const* argv[]) {
  // Create a Server Socket
  // This socket is a TCP Socket that will be used.
  // Socket will return an integer that will be used by connect (client), accept (server), send, bind and recv.
  // AF_INET is for IPV4, AF_INET6 for IPV6
  // SOCK_STREAM indicates the type, This is set for TCP
  // SOCK_DGRAM indicates for the type a datagram which is UDP
  // 0 indicates a protocol, if multiple protocols exist when type is selected. 0 is used here to indicate there is no additional protocols for the type.
  int servSockD = socket(AF_INET, SOCK_STREAM, 0);
  int clientSocket;

  // This is the message that will be sent to the client.
  char serMsg[255] = "Connection established.";

  // Need the address structure to hold the IP Address and port number as will as Adress type.
  // The following structure is for IPV4, for IPV6 we would be using sockaddr_in6 instead.
  struct sockaddr_in servAddr;

  // Set the transport type. Here we are setting it to TCP and IPV4. For IPV6 we would be using AF_INET6 and member would be sin6_family
  servAddr.sin_family = AF_INET;

  /*A couple of things here,
    1) Here you are setting the port number that the server is using.
    2) You are using the C function htons(). This function is needed to convert Little Endian to Big Endian. All network traffic is Big Endian. htons stands for host to network short. If the machine is already in Big Endian, this is ignored.
    3) For IPV6 this would be servAddr.sin6_port
  */ 
  servAddr.sin_port = htons(9191);

  // Sets the IP address of the host. Here it will be any of the interfaces on the machine.
  // (Keep in mind that you can, on a server have more than one interface. This is normal.)
  // For IPV6 this would be servAddr.sin6_addr
  servAddr.sin_addr.s_addr = htonl(INADDR_ANY);
  // htonl (host to network long)

  // Here you are going to bind the server address information to the socket you created earlier.
  // An error can occur with bind, for example, if the port and address are already in use.
  if (bind(servSockD, (struct sockaddr*)&servAddr, sizeof(servAddr)) < 0) {
    perror("Error binding to socket\n");
    return -1;
  }

  // Open the socket until a connection is established. This must be called after bind, or an error will occur.
  if (listen(servSockD, 1) < 0) {
    perror("Error with listening on socket\n");
    return -1;
  }
  
  printf("Waiting for Client to connect...\n\n");
  
  // Here we are creating a client socket that we can send the message to. This function requires at least the server socket to make the logical connection between the client socket and server socket (process blocked until client connects).
  // The file descripter returned from this function call should be closed when the connection is closed.
  if ((clientSocket = accept(servSockD, NULL, NULL)) < 0) {
    perror("Error accepting connection\n");
    return -1;
  }

  printf("Connection from Client established, now using the Client socket to write...\n\n");
  // Now send data back to the client.
  send(clientSocket, serMsg, sizeof(serMsg), 0);

  printf("Message to Client sent.\n\n");
  // Now the server will get a message from the client using the same socket.

  recv(clientSocket, serMsg, sizeof(serMsg), 0);
  
  printf("Message from Client:\n  %s\n", serMsg);

  printf("Send a message to the Client:\n  ");
  fgets(serMsg, sizeof(serMsg), stdin);
  send(clientSocket, serMsg, sizeof(serMsg), 0);

  // For formatting purposes
  printf("\n");

  // For the server software, you should close the connection, so you can accept another incomming request from another client.
  close(clientSocket);

  return 0;
}
