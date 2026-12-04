#include<stdio.h>
#include<stdlib.h>
#include<string.h>
#include<netinet/in.h>
#include<sys/socket.h>
#include<sys/types.h>
#include<arpa/inet.h>

int main(int argc, char **argv) {
  // Same as server, we are creating a Socket for the client to send and receive data
  int CsockD = socket(AF_INET, SOCK_STREAM, 0);

  // Check to see if the socket was created successfully
  if (CsockD < 0) {
    perror("Error creating a socket\n");
    return -1;
  }
  
  // Need to also setup the server address you are sending to
  struct sockaddr_in serverAddr;

  // We are using TCP
  serverAddr.sin_family = AF_INET;

  // This is the port that the server is listening on.
  serverAddr.sin_port = htons(9191);

  // This should be set to the address of the server, since both the client and server are running on the same machine, we could use INADDR_ANY for both.
  serverAddr.sin_addr.s_addr = INADDR_ANY;
  // If the server is on a different machine, this address must be set to the server address.
  
  // This is set to the IP address on my home network. 
  // This should be set to the IP address of the server which can be on any remote network and on a separate machine.
  // This will convert an IP address from text to binary format.
  if (inet_pton(AF_INET, "10.26.215.243", &serverAddr.sin_addr) <= 0) {
    perror("Error converting IP address\n");
    return -1;
  }

  // Attempt to connect to the server.
  int connectionStatus = connect(CsockD, (struct sockaddr*)&serverAddr, sizeof(serverAddr));

  // Connection is made at this point
  if (connectionStatus == -1) {
    // Connection was unsuccesful and need to return an error.
    perror("Error connecting to server: Server may not be running\n");
    // With all programs, you should return an error code if it did not work correctly.
    return -1;
  } else {
    // Prepare to receive data from the server.
    char strData[255];

    printf("Connection to Server established, retrieving message...\n\n");

    // Using the socket, receive the data from the server
    recv(CsockD, strData, sizeof(strData), 0);

    // Output to the user the message received from the client.
    printf("Message from Server:\n  %s\n\n", strData);

    printf("Send a message to the Server:\n  ");
    // Send a message back to the server.
    fgets(strData, sizeof(strData), stdin);
    send(CsockD, strData, sizeof(strData), 0);

    // For formatting purposes
    printf("\n");

    recv(CsockD, strData, sizeof(strData), 0);
    printf("Message from Server:\n  %s\n", strData);
  }
  return 0;
}
